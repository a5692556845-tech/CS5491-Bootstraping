"""Exact shared-prefix bootstrap placement for the supplied Transformer DAGs.

MILP: integer input levels, producer-level refresh decisions, edge-level routes.
Free downward switching is represented by an inequality and materialized later.
The handout's dag_builder.py remains the authoritative, unmodified scorer.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import platform
import time

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_array

import dag_builder as db

ROOT = Path(__file__).resolve().parent


def get_graph(block):
    if block == "mlp":
        return db.get_mlp_empty()
    if block == "attn":
        return db.get_attn_empty()
    if block == "combined":
        an, ae = db.get_attn_empty()
        mn, me = db.get_mlp_empty()
        mn = [n for n in mn if n[0] != "X_in_mlp"]
        me = [("X_out_attn" if u == "X_in_mlp" else u, v, ct)
              for u, v, ct in me]
        return an + mn, ae + me
    raise ValueError(f"Unknown block: {block}")


def get_baseline(block):
    return {"mlp": db.get_mlp_baseline_inserted,
            "attn": db.get_attn_baseline_inserted,
            "combined": db.get_baseline}[block]()


def validate_graph(nodes, edges, latency, l_max):
    names = [n[0] for n in nodes]
    if not names or len(set(names)) != len(names):
        raise ValueError("Node names must be nonempty and unique")
    outgoing = {n: [] for n in names}
    pairs = set()
    for u, v, ct in edges:
        if u not in outgoing or v not in outgoing or (u, v) in pairs:
            raise ValueError("Unknown endpoint or duplicate edge")
        if not isinstance(ct, int) or ct <= 0:
            raise ValueError("Ciphertext counts must be positive integers")
        pairs.add((u, v))
        outgoing[u].append(ct)
    db._topological_order(nodes, edges)
    affine = {}
    has_pred = {v for _, v, _ in edges}
    for name, op, d, _ in nodes:
        if op in {"Bootstrap1", "Bootstrap2", "Modswitch"}:
            raise ValueError("Optimizer requires an empty graph")
        if not isinstance(d, int) or not 0 <= d <= l_max:
            raise ValueError("Invalid level cost")
        if op not in latency:
            raise ValueError(f"Missing latency function: {op}")
        if name not in has_pred and (op != "Identity" or d != 0 or
                                    any(latency[op](l) != 0 for l in range(l_max + 1))):
            raise ValueError("Source must be a zero-cost Identity input boundary")
        # Check every integer in the valid domain, rather than silently fitting
        # a nonlinear function to a line. Only affine latency is supported here.
        c0 = float(latency[op](d))
        slope = float(latency[op](d + 1) - c0) if d < l_max else 0.0
        intercept = c0 - slope * d
        for level in range(d, l_max + 1):
            cost = float(latency[op](level))
            if not math.isfinite(cost) or cost < 0 or not math.isclose(
                    cost, slope * level + intercept, abs_tol=1e-7):
                raise ValueError(f"Latency must be finite, nonnegative and affine: {op}")
        affine[name] = (slope, intercept)
    for u, counts in outgoing.items():
        if len(set(counts)) > 1:
            raise ValueError(f"Fan-out tensor count is inconsistent: {u}")
    for op in ("Bootstrap1", "Bootstrap2", "Modswitch"):
        if op not in latency:
            raise ValueError(f"Missing latency function: {op}")
    if any(abs(latency["Modswitch"](l)) > 1e-10 for l in range(l_max + 1)):
        raise ValueError("This formulation requires free Modswitch")
    for op in ("Bootstrap1", "Bootstrap2"):
        costs = [float(latency[op](l)) for l in range(l_max + 1)]
        if min(costs) <= 0 or not all(math.isclose(c, costs[0]) for c in costs):
            raise ValueError("Bootstrap latency must be a positive constant")
    return affine, outgoing


def solve(nodes, edges, l_init, l_max=14, latency=None, time_limit=120.0):
    """Return a fully materialized placement plus the MILP certificate.

    One B1 and one B2 at the same producer are dominated by B1 alone: B1's
    output can be switched down for free. Therefore b1[u] + b2[u] <= 1 is exact.
    A raw route and a refreshed route may still coexist at a fan-out.
    """
    if (not isinstance(l_init, int) or not isinstance(l_max, int)
            or not 0 <= l_init <= l_max or l_max < 1):
        raise ValueError("Require integer 0 <= L_init <= L_max and L_max >= 1")
    table = db.LATENCY if latency is None else latency
    affine, outgoing = validate_graph(nodes, edges, table, l_max)
    idx, lower, upper, objective = {}, [], [], []

    def variable(key, lo, hi, cost=0.0):
        idx[key] = len(lower)
        lower.append(lo)
        upper.append(hi)
        objective.append(cost)

    has_pred = {v for _, v, _ in edges}
    for name, _, d, _ in nodes:
        lo, hi = (d, l_max) if name in has_pred else (l_init, l_init)
        if lo < d:
            return {"status": "infeasible", "message": "Source level underflow"}
        variable(("level", name), lo, hi, affine[name][0])
    producers = [n[0] for n in nodes if outgoing[n[0]]]
    for u in producers:
        ct = outgoing[u][0]
        variable(("b1", u), 0, 1, ct * table["Bootstrap1"](0))
        variable(("b2", u), 0, int(ct in (8, 16)), ct / 2 * table["Bootstrap2"](0))
    for u, v, _ in edges:
        variable(("route", u, v), 0, 1)

    rows, cols, values, rhs = [], [], [], []

    def le(terms, bound):
        row = len(rhs)
        for key, coefficient in terms.items():
            rows.append(row)
            cols.append(idx[key])
            values.append(coefficient)
        rhs.append(bound)

    d_of = {n: d for n, _, d, _ in nodes}
    for u in producers:
        le({("b1", u): 1, ("b2", u): 1}, 1)
    for u, v, _ in edges:
        # raw route: level[v] <= level[u] - d[u]
        le({("level", v): 1, ("level", u): -1,
            ("route", u, v): -l_max}, -d_of[u])
        le({("route", u, v): 1, ("b1", u): -1, ("b2", u): -1}, 0)
        # If route==1 and b2==1, cap the delivered level at L_max-1.
        le({("level", v): 1, ("b2", u): 1,
            ("route", u, v): 1}, l_max + 1)
    matrix = coo_array((values, (np.asarray(rows, dtype=np.int32),
                                  np.asarray(cols, dtype=np.int32))),
                       shape=(len(rhs), len(idx))).tocsc()
    started = time.perf_counter()
    result = milp(np.asarray(objective), integrality=np.ones(len(idx)),
                  bounds=Bounds(lower, upper),
                  constraints=LinearConstraint(matrix, -np.inf, rhs),
                  options={"time_limit": time_limit, "mip_rel_gap": 0.0})
    elapsed = time.perf_counter() - started
    if result.x is None:
        return {"status": "infeasible" if result.status == 2 else "no_solution",
                "message": result.message, "solve_seconds": elapsed}
    rounded = np.rint(result.x).astype(int)
    if np.max(np.abs(result.x - rounded)) > 1e-5:
        raise RuntimeError("Solver returned nonintegral decision variables")
    levels = {n: int(rounded[idx[("level", n)]]) for n, *_ in nodes}
    boot = {u: (1 if rounded[idx[("b1", u)]] else 2)
            for u in producers
            if rounded[idx[("b1", u)]] or rounded[idx[("b2", u)]]}
    routes = {(u, v): bool(rounded[idx[("route", u, v)]]) for u, v, _ in edges}
    placed_nodes, placed_edges, chains = materialize(
        nodes, edges, levels, boot, routes, l_max)
    score = verify_placement(nodes, edges, placed_nodes, placed_edges,
                             chains, l_init, l_max, table)
    constant = sum(b for _, b in affine.values())
    model_cost = float(result.fun + constant)
    if not math.isclose(score["latency"], model_cost, abs_tol=1e-5):
        raise RuntimeError("Materialized scorer disagrees with MILP objective")
    bound = getattr(result, "mip_dual_bound", None)
    return {"status": "optimal" if result.status == 0 else "feasible",
            "message": result.message, "l_init": l_init, "l_max": l_max,
            "latency_ms": score["latency"],
            "lower_bound_ms": float(bound + constant) if bound is not None else None,
            "mip_gap": float(getattr(result, "mip_gap", float("nan"))),
            "mip_nodes": int(getattr(result, "mip_node_count", 0)),
            "solve_seconds": elapsed, "variables": len(idx), "constraints": len(rhs),
            "b1": score["b1"], "b2": score["b2"],
            "bootstraps": score["b1"] + score["b2"],
            "depth": score["depth"], "budget": score["budget"],
            "utilization": score["utilization"],
            "nodes": placed_nodes, "edges": placed_edges, "chains": chains,
            "levels": {n: {"in": score["l_in"][n], "out": score["l_out"][n]}
                       for n, *_ in placed_nodes}}


def materialize(nodes, edges, levels, boot, routes, l_max):
    """Intern every nonempty chain prefix; never copy a shared Bootstrap."""
    placed_nodes, placed_edges, chains = list(nodes), [], []
    d_of = {n: d for n, _, d, _ in nodes}
    prefixes = {}
    used_names = set(d_of)

    def intern(u, prefix, parent, op, drop, ct):
        key = (u, tuple(prefix))
        if key not in prefixes:
            name = f"insert_{len(prefixes):03d}_{op}"
            while name in used_names:
                name += "_"
            used_names.add(name)
            prefixes[key] = name
            placed_nodes.append((name, op, drop, f"after {u}: {' / '.join(prefix)}"))
            placed_edges.append((parent, name, ct))
        return prefixes[key]

    for u, v, ct in edges:
        parent, capacity, prefix, path = u, levels[u] - d_of[u], [], []
        if routes[(u, v)]:
            kind = boot[u]
            prefix.append(f"B{kind}")
            parent = intern(u, prefix, u, f"Bootstrap{kind}", 0, ct)
            path.append(parent)
            capacity = l_max - (kind == 2)
        target = levels[v]
        if capacity < target:
            raise RuntimeError("Route does not provide enough levels")
        if capacity > target:
            prefix.append(f"M({target})")
            parent = intern(u, prefix, parent, "Modswitch", capacity - target, ct)
            path.append(parent)
        placed_edges.append((parent, v, ct))
        chains.append({"from": u, "to": v, "ct": ct, "chain": prefix,
                       "inserted_nodes": path, "delivered_level": target})
    return placed_nodes, placed_edges, chains


def verify_placement(original_nodes, original_edges, nodes, edges, chains,
                     l_init, l_max=14, latency=None):
    """Independent structural/range checks followed by the reference scorer."""
    table = db.LATENCY if latency is None else latency
    originals = {n[0]: tuple(n) for n in original_nodes}
    node_of = {n[0]: tuple(n) for n in nodes}
    if len(node_of) != len(nodes) or not originals.items() <= node_of.items():
        raise ValueError("Original nodes changed or names duplicated")
    expected = {(u, v): ct for u, v, ct in original_edges}
    actual_edges = set(map(tuple, edges))
    if len(actual_edges) != len(edges) or len(chains) != len(expected):
        raise ValueError("Duplicate edges or missing original chains")
    required, visited, seen_chains, prefix_nodes = set(), set(originals), set(), {}
    for c in chains:
        u, v, ct = c["from"], c["to"], c["ct"]
        if expected.get((u, v)) != ct or (u, v) in seen_chains:
            raise ValueError("Original edge changed or duplicated")
        seen_chains.add((u, v))
        path = c["inserted_nodes"]
        if any(n in originals for n in path):
            raise ValueError("Inserted path cannot reuse an original operator")
        if len(path) > 2 or len(path) != len(c["chain"]):
            raise ValueError("Invalid chain length")
        ops = [node_of[n][1] for n in path]
        if ops not in ([], ["Bootstrap1"], ["Bootstrap2"], ["Modswitch"],
                        ["Bootstrap1", "Modswitch"], ["Bootstrap2", "Modswitch"]):
            raise ValueError("Invalid chain operators")
        for i, name in enumerate(path):
            key = (u, tuple(c["chain"][:i + 1]))
            if key in prefix_nodes and prefix_nodes[key] != name:
                raise ValueError("Common prefixes must share their inserted node")
            prefix_nodes[key] = name
        vertices = [u] + path + [v]
        required.update((a, b, ct) for a, b in zip(vertices, vertices[1:]))
        visited.update(path)
    if required != actual_edges or visited != set(node_of):
        raise ValueError("Inserted DAG has missing or extraneous elements")
    score = db.evaluate_dag(nodes, edges, l_init, l_max, table)
    if score is None:
        raise ValueError("Level underflow in reconstructed placement")
    for n, op, d, _ in nodes:
        if not 0 <= score["l_in"][n] <= l_max or not 0 <= score["l_out"][n] <= l_max:
            raise ValueError("Level out of valid range")
        if op == "Modswitch" and d <= 0:
            raise ValueError("Modswitch must strictly lower the level")
        if n not in originals and len([1 for _, v, _ in edges if v == n]) != 1:
            raise ValueError("Inserted operators require one input")
        if op in {"Bootstrap1", "Bootstrap2"}:
            if d != 0:
                raise ValueError("Bootstrap must have zero level cost")
            counts = [ct for _, v, ct in edges if v == n]
            if len(counts) != 1 or (op == "Bootstrap2" and counts[0] not in (8, 16)):
                raise ValueError("Illegal Bootstrap ciphertext count")
    for c in chains:
        predecessor = (c["inserted_nodes"] or [c["from"]])[-1]
        if score["l_out"][predecessor] != c["delivered_level"]:
            raise ValueError("Chain level disagrees with explicit DAG")
        if score["l_in"][c["to"]] != c["delivered_level"]:
            raise ValueError("Incoming levels are not aligned")
    b1, b2, budget = db.budget_of(nodes, edges, l_init, l_max)
    depth = db.depth_of(nodes, edges)
    return dict(score, b1=b1, b2=b2, depth=depth, budget=budget,
                utilization=depth / budget if budget else 0.0)


def baseline_results():
    """Reproduce all 45 baseline instances before doing any optimization."""
    records = []
    for block, expected_depth, expected_b1, expected_b2 in (
            ("mlp", 26, 5, 4), ("attn", 62, 9, 8), ("combined", 88, 14, 12)):
        nodes, edges = get_baseline(block)
        for level in range(15):
            score = db.evaluate_dag(nodes, edges, level, 14)
            if score is None:
                raise AssertionError("Handout baseline is infeasible")
            b1, b2, budget = db.budget_of(nodes, edges, level, 14)
            depth = db.depth_of(nodes, edges)
            assert (depth, b1, b2) == (expected_depth, expected_b1, expected_b2)
            if block == "mlp":
                assert abs(score["latency"] - (28129.6897 + 0.16 * level)) < 1e-6
            if block == "attn":
                assert abs(score["latency"] - 53558.1718) < 1e-6
            if block == "combined" and level == 9:
                assert abs(score["latency"] - 81688.8215) < 1e-6
            records.append(dict(block=block, l_init=level,
                                latency_ms=score["latency"], b1=b1, b2=b2,
                                depth=depth, budget=budget, utilization=depth / budget))
    return records


def write_csv(path, records):
    with Path(path).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--block", choices=["mlp", "attn", "combined", "all"], default="all")
    parser.add_argument("--levels", type=int, nargs="+", default=list(range(15)))
    parser.add_argument("--time-limit", type=float, default=120.0, help="seconds per instance")
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    if any(not 0 <= l <= 14 for l in args.levels) or args.time_limit <= 0:
        parser.error("Levels must be 0..14; time limit must be positive")
    args.output.mkdir(parents=True, exist_ok=True)
    baselines = baseline_results()
    write_csv(args.output / "baselines.csv", baselines)
    blocks = ["mlp", "attn"] if args.block == "all" else [args.block]
    summary = []
    for block in blocks:
        nodes, edges = get_graph(block)
        for level in args.levels:
            sol = solve(nodes, edges, level, time_limit=args.time_limit)
            sol["block"] = block
            (args.output / f"{block}_L{level:02}.json").write_text(
                json.dumps(sol, indent=2, ensure_ascii=False, allow_nan=False), encoding="utf-8")
            if sol["status"] not in ("optimal", "feasible"):
                raise RuntimeError(f"No placement: {block} L={level}: {sol}")
            baseline = next(r["latency_ms"] for r in baselines
                            if r["block"] == block and r["l_init"] == level)
            row = {key: sol[key] for key in (
                "block", "l_init", "status", "latency_ms", "lower_bound_ms", "mip_gap",
                "b1", "b2", "bootstraps", "depth", "budget", "utilization", "solve_seconds")}
            row.update(baseline_ms=baseline, improvement_pct=100 * (1 - sol["latency_ms"] / baseline))
            summary.append(row)
            print(f"{block:8} L={level:2}: {sol['latency_ms']:12.4f} ms  "
                  f"B1={sol['b1']:2} B2={sol['b2']:2} {sol['status']:8} "
                  f"saved={row['improvement_pct']:.2f}%  {sol['solve_seconds']:.3f}s", flush=True)
    write_csv(args.output / ("summary.csv" if args.block == "all" else f"summary_{args.block}.csv"), summary)
    manifest = dict(python=platform.python_version(), scipy=scipy.__version__,
                    numpy=np.__version__, platform=platform.platform(),
                    command_blocks=blocks, levels=args.levels,
                    source_sha256={name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                                   for name in ("dag_builder.py", "dag_solver_example.py", "solver.py")})
    (args.output / f"manifest_{args.block}.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
