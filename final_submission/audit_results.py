"""Audit saved placements and optionally solve a separate discrete-level MILP.

The audit model tabulates node costs at every integer level. Each original edge
selects raw/B1/B2 delivery separately, and BOTH refresh types may be active at
the same producer. It does not use solver.solve, its big-M inequalities, affine
objective fitting, materialization, or its one-refresh-type dominance rule.
Both formulations use the SciPy/HiGHS backend; this is a formulation cross-check,
not a comparison between different optimization engines.
"""
from __future__ import annotations

import argparse
import csv
from datetime import datetime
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
import solver

ROOT = Path(__file__).resolve().parent
BLOCKS = ("mlp", "attn", "combined")


def discrete_optimum(nodes, edges, l_init, l_max=14, table=None, time_limit=120):
    """Use level one-hot variables and edge route/target-level variables.

    z[v,h] selects v's input level. y[u,v,k,t] supplies target level k by
    route t=raw/B1/B2. For each incoming edge, sum_t y[u,v,k,t]=z[v,k].
    A raw route at k requires z[u,h] with h >= k+d[u]. Shared activations
    b[u,t] pay once and bound the edge's sum_k y[u,v,k,t]. No constraint
    excludes simultaneous B1 and B2. Switching below a route's capacity
    represents a free Modswitch, thus covering all six allowed chains.
    """
    table = db.LATENCY if table is None else table
    info = {n: (op, d) for n, op, d, _ in nodes}
    incoming = {v for _, v, _ in edges}
    outgoing = {u: [] for u in info}
    for u, v, ct in edges:
        outgoing[u].append((v, ct))
    domains = {v: ([l_init] if v not in incoming else list(range(d, l_max + 1)))
               for v, (_, d) in info.items()}
    if any(min(domains[v]) < info[v][1] for v in domains):
        return {"status": "infeasible"}
    keys, costs, indices = [], [], {}

    def var(key, cost=0):
        indices[key] = len(keys)
        keys.append(key)
        costs.append(cost)

    for v, (op, _) in info.items():
        for h in domains[v]:
            var(("z", v, h), table[op](h))
    for u, successors in outgoing.items():
        if successors:
            ct = successors[0][1]
            assert all(n == ct for _, n in successors)
            var(("b", u, 1), ct * table["Bootstrap1"](0))
            if ct in (8, 16):
                var(("b", u, 2), (ct // 2) * table["Bootstrap2"](0))
    allowed = {}
    for u, v, ct in edges:
        for k in domains[v]:
            routes = [0, 1] + ([2] if ct in (8, 16) and k <= l_max - 1 else [])
            allowed[u, v, k] = routes
            for t in routes:
                var(("y", u, v, k, t))

    rr, cc, vv, low, high = [], [], [], [], []

    def constraint(terms, lo=-np.inf, hi=np.inf):
        i = len(low)
        for key, value in terms:
            rr.append(i)
            cc.append(indices[key])
            vv.append(value)
        low.append(lo)
        high.append(hi)

    for v in info:
        constraint([(("z", v, h), 1) for h in domains[v]], 1, 1)
    for u, v, ct in edges:
        for k in domains[v]:
            constraint([(("y", u, v, k, t), 1) for t in allowed[u, v, k]]
                       + [(("z", v, k), -1)], 0, 0)
            constraint([(("y", u, v, k, 0), 1)]
                       + [(("z", u, h), -1) for h in domains[u]
                          if h - info[u][1] >= k], hi=0)
        # At most one delivery is selected on this edge. If its raw target is
        # >= q, the producer input must be >= q+d[u]. These cumulative cuts
        # retain every integer solution while tightening the LP relaxation.
        for q in domains[v]:
            constraint([(("y", u, v, k, 0), 1) for k in domains[v] if k >= q]
                       + [(("z", u, h), -1) for h in domains[u]
                          if h - info[u][1] >= q], hi=0)
        for t in (1, 2):
            if ("b", u, t) in indices:
                constraint([(("y", u, v, k, t), 1) for k in domains[v]
                            if t in allowed[u, v, k]]
                           + [(("b", u, t), -1)], hi=0)
    matrix = coo_array((vv, (np.asarray(rr, dtype=np.int32),
                            np.asarray(cc, dtype=np.int32))),
                       shape=(len(low), len(keys))).tocsc()
    start = time.perf_counter()
    result = milp(np.asarray(costs), integrality=np.ones(len(keys)),
                  bounds=Bounds(np.zeros(len(keys)), np.ones(len(keys))),
                  constraints=LinearConstraint(matrix, low, high),
                  options={"mip_rel_gap": 0.0, "time_limit": time_limit})
    return {"status": "optimal" if result.status == 0 else str(result.message),
            "latency_ms": None if result.fun is None else float(result.fun),
            "lower_bound_ms": float(getattr(result, "mip_dual_bound", np.nan)),
            "mip_gap": float(getattr(result, "mip_gap", np.nan)),
            "solve_seconds": time.perf_counter() - start,
            "variables": len(keys), "constraints": len(low)}


def decomposition(placed):
    """Charge each real DAG node once, including shared refresh nodes."""
    incoming_ct = {v: ct for _, v, ct in placed["edges"]}
    totals = {"ordinary_ms": 0.0, "bootstrap1_ms": 0.0,
              "bootstrap2_ms": 0.0, "modswitch_ms": 0.0}
    detail = []
    for n, op, d, label in placed["nodes"]:
        lin = placed["levels"][n]["in"]
        factor = incoming_ct[n] if op == "Bootstrap1" else (
            incoming_ct[n] // 2 if op == "Bootstrap2" else 1)
        cost = db.LATENCY[op](lin) * factor
        group = {"Bootstrap1": "bootstrap1_ms", "Bootstrap2": "bootstrap2_ms",
                 "Modswitch": "modswitch_ms"}.get(op, "ordinary_ms")
        totals[group] += cost
        detail.append({"block": placed["block"], "l_init": placed["l_init"],
                       "node": n, "operator": op, "input_level": lin,
                       "output_level": placed["levels"][n]["out"],
                       "charged_units": factor, "cost_ms": cost, "label": label})
    totals["total_ms"] = sum(totals.values())
    assert math.isclose(totals["total_ms"], placed["latency_ms"], abs_tol=1e-6)
    return totals, detail


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--independent", action="store_true",
                        help="Re-solve all 45 inputs with the discrete-level audit model")
    parser.add_argument("--time-limit", type=float, default=120)
    args = parser.parse_args()
    out = ROOT / "results/audit"
    out.mkdir(exist_ok=True)
    totals, details, certificates, thresholds = [], [], [], []
    for block in BLOCKS:
        nodes, edges = solver.get_graph(block)
        previous = None
        for level in range(15):
            placed = json.loads((ROOT / "results" / f"{block}_L{level:02}.json").read_text(encoding="utf-8"))
            score = solver.verify_placement(nodes, edges, placed["nodes"], placed["edges"],
                                            placed["chains"], level)
            assert placed["status"] == "optimal" and placed["mip_gap"] == 0
            assert math.isclose(score["latency"], placed["lower_bound_ms"], abs_tol=1e-5)
            component, detail = decomposition(placed)
            totals.append({"block": block, "l_init": level, **component,
                           "b1_units": placed["b1"], "b2_units": placed["b2"]})
            details.extend(detail)
            if previous is not None:
                assert component["total_ms"] <= previous["total_ms"] + 1e-5
                drop = previous["total_ms"] - component["total_ms"]
                if drop > 1e-5:
                    thresholds.append({"block": block, "from_l_init": level - 1,
                                       "to_l_init": level, "total_drop_ms": drop,
                                       **{k.replace("_ms", "_drop_ms"): previous[k] - component[k]
                                          for k in ("ordinary_ms", "bootstrap1_ms", "bootstrap2_ms")}})
            previous = component
            if args.independent:
                cert = discrete_optimum(nodes, edges, level, time_limit=args.time_limit)
                assert cert["status"] == "optimal", (block, level, cert)
                assert cert["mip_gap"] < 1e-8
                error = abs(cert["latency_ms"] - component["total_ms"])
                assert error < 1e-5, (block, level, error)
                certificates.append({"block": block, "l_init": level, **cert,
                                     "difference_from_saved_ms": error})
                print(f"{block:8} L={level:2} independent={cert['latency_ms']:.4f} ms "
                      f"gap={cert['mip_gap']:.2g} difference={error:.3g}", flush=True)
    write_csv(out / "latency_breakdown.csv", totals)
    write_csv(out / "node_costs.csv", details)
    write_csv(out / "threshold_changes.csv", thresholds)
    if args.independent:
        write_csv(out / "independent_certificates.csv", certificates)
        record = {"audit_date": datetime.now().astimezone().isoformat(), "instances": len(certificates),
                  "model": "tabulated node levels and per-edge delivery routes; both refresh types allowed",
                  "backend": "SciPy milp / HiGHS (also used by the compact model)",
                  "python": platform.python_version(), "numpy": np.__version__, "scipy": scipy.__version__,
                  "max_absolute_difference_ms": max(c["difference_from_saved_ms"] for c in certificates),
                  "source_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                                    for name in ("solver.py", "audit_results.py", "dag_builder.py")}}
        (out / "manifest.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"Checked 45 placements; found {len(thresholds)} discontinuities across the three blocks.")
    print(json.dumps(thresholds, indent=2))


if __name__ == "__main__":
    main()
