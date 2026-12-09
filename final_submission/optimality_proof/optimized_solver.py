"""Exact threshold-cover placement and certified adaptive input profiles.

New implementation; reference_solver.py is a byte-preserved baseline copy.
Threshold levels are CONTINUOUS. Only producer bootstrap choices are integer.
With choices fixed, all remaining constraints are difference inequalities with
integer RHS (a network matrix), so an integral optimum exists. Nonnegative
level slopes let us recover the componentwise least integral feasible levels
by one reverse-topological pass, without relying on numerical rounding of LPs.

This is a project-specific formulation, not the Orbit implementation. The
profile module separately adapts Orbit 2026's complete boundary-profile DP.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
from pathlib import Path
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_array

import dag_builder as db
import reference_solver as ref


class Model:
    def __init__(self):
        self.index, self.lo, self.hi, self.c, self.integer = {}, [], [], [], []
        self.rows, self.cols, self.values, self.rhs, self.seen = [], [], [], [], set()
        self.constant = 0.0

    def var(self, key, lo=0, hi=1, cost=0.0, integer=False):
        self.index[key] = len(self.c)
        self.lo.append(lo)
        self.hi.append(hi)
        self.c.append(cost)
        self.integer.append(int(integer))

    def le(self, terms, bound):
        terms = {self.index[k]: v for k, v in terms.items() if v}
        signature = (tuple(sorted(terms.items())), float(bound))
        if signature in self.seen or (not terms and bound >= 0):
            return
        self.seen.add(signature)
        row = len(self.rhs)
        for col, value in terms.items():
            self.rows.append(row)
            self.cols.append(col)
            self.values.append(value)
        self.rhs.append(bound)

    def run(self, time_limit, lp=False):
        matrix = coo_array((self.values,
                            (np.asarray(self.rows, dtype=np.int32),
                             np.asarray(self.cols, dtype=np.int32))),
                           shape=(len(self.rhs), len(self.c))).tocsc()
        return milp(np.asarray(self.c),
                    integrality=np.zeros(len(self.c)) if lp else self.integer,
                    bounds=Bounds(self.lo, self.hi),
                    constraints=LinearConstraint(matrix, -np.inf, self.rhs),
                    options={"time_limit": time_limit, "mip_rel_gap": 0.0})


def build_model(nodes, edges, l_init, l_max=14, latency=None,
                formulation="threshold", output_level=None):
    if not isinstance(l_init, int) or not 0 <= l_init <= l_max or l_max < 1:
        raise ValueError("Require integer 0 <= L_init <= L_max")
    table = db.LATENCY if latency is None else latency
    affine, outgoing = ref.validate_graph(nodes, edges, table, l_max)
    if any(slope < -1e-9 for slope, _ in affine.values()):
        raise ValueError("Optimized recovery requires nonnegative level slopes")
    m = Model()
    pred = {v for _, v, _ in edges}
    sources = {u for u, *_ in nodes if u not in pred}
    sinks = {u for u, *_ in nodes if not outgoing[u]}
    if output_level is not None:
        if len(sinks) != 1 or not isinstance(output_level, int) or not 0 <= output_level <= l_max:
            raise ValueError("An output target requires one sink and an integer level")
    d_of = {u: d for u, _, d, _ in nodes}
    fixed = {u: l_init for u in sources}
    if output_level is not None:
        sink = next(iter(sinks))
        target = output_level + d_of[sink]
        if sink in fixed and fixed[sink] != target:
            raise ValueError("Inconsistent source/output levels")
        fixed[sink] = target
    producers = [u for u, *_ in nodes if outgoing[u]]
    for u in producers:
        ct = outgoing[u][0]
        m.var(("b1", u), cost=ct * table["Bootstrap1"](0), integer=True)
        if ct in (8, 16):
            m.var(("b2", u), cost=ct / 2 * table["Bootstrap2"](0), integer=True)
            m.le({("b1", u): 1, ("b2", u): 1}, 1)
    if formulation == "threshold":
        # Fixed indicators (including invalid k>L_max) are eliminated exactly.
        for u, _, d, _ in nodes:
            slope, intercept = affine[u]
            if u in fixed:
                m.constant += slope * fixed[u] + intercept
            else:
                m.constant += slope * d + intercept
                for k in range(d + 1, l_max + 1):
                    m.var(("x", u, k), cost=slope)

        def threshold_term(u, k, coefficient, terms):
            if u in fixed:
                return coefficient * int(k <= fixed[u] and k <= l_max)
            if k <= d_of[u]:
                return coefficient
            if k > l_max:
                return 0
            key = ("x", u, k)
            terms[key] = terms.get(key, 0) + coefficient
            return 0

        def threshold_le(items, boot_terms=()):
            terms, constant = {}, 0
            for u, k, coefficient in items:
                constant += threshold_term(u, k, coefficient, terms)
            for key, coefficient in boot_terms:
                terms[key] = terms.get(key, 0) + coefficient
            m.le(terms, -constant)

        for u, _, d, _ in nodes:
            for k in range(d + 1, l_max):
                threshold_le([(u, k + 1, 1), (u, k, -1)])
        for u, v, _ in edges:
            for k in range(1, l_max + 1):
                boots = [(("b1", u), -1)]
                if ("b2", u) in m.index and k < l_max:
                    boots.append((("b2", u), -1))
                # Need target k: either raw provides k, or a suitable shared B.
                threshold_le([(v, k, 1), (u, k + d_of[u], -1)], boots)
    elif formulation == "relaxed_levels":
        # Ablation: original compact model, only level integrality removed.
        # Binary routes fixed => integer-RHS difference constraints in levels.
        for u, _, d, _ in nodes:
            lo, hi = (fixed[u], fixed[u]) if u in fixed else (d, l_max)
            m.var(("level", u), lo, hi, affine[u][0])
            m.constant += affine[u][1]
        for u, v, _ in edges:
            m.var(("route", u, v), integer=True)
            m.le({("level", v): 1, ("level", u): -1,
                  ("route", u, v): -l_max}, -d_of[u])
            terms = {("route", u, v): 1, ("b1", u): -1}
            if ("b2", u) in m.index:
                terms[("b2", u)] = -1
                m.le({("level", v): 1, ("b2", u): 1,
                      ("route", u, v): 1}, l_max + 1)
            m.le(terms, 0)
    else:
        raise ValueError("Unknown formulation")
    # A sink with target+d > L_max is deliberately infeasible.
    if any(h < d_of[u] or h > l_max for u, h in fixed.items()):
        m.le({}, -1)
    return m, table, outgoing, sources


def recover_levels(nodes, edges, boot, l_init, l_max, output_level=None):
    """Least feasible levels for fixed boot availability; no edge-route bits."""
    topo, succ, pred = db._topological_order(nodes, edges)
    d = {u: drop for u, _, drop, _ in nodes}
    levels = dict(d)
    if output_level is not None:
        sinks = [u for u in topo if not succ[u]]
        if len(sinks) != 1:
            raise ValueError("Expected one sink")
        levels[sinks[0]] += output_level
    for u in reversed(topo):
        cap = l_max if boot.get(u) == 1 else l_max - 1 if boot.get(u) == 2 else -1
        for v in succ[u]:
            if levels[v] > cap:
                levels[u] = max(levels[u], levels[v] + d[u])
    for u in topo:
        if not pred[u]:
            if levels[u] > l_init:
                raise RuntimeError("Recovered source requires too many levels")
            levels[u] = l_init
        if levels[u] > l_max:
            raise RuntimeError("Recovered level exceeds L_max")
    return levels


def solution_from_decisions(nodes, edges, levels, boot, l_init, l_max, table):
    d = {u: drop for u, _, drop, _ in nodes}
    routes = {(u, v): levels[v] > levels[u] - d[u] for u, v, _ in edges}
    used = {u for (u, _), enabled in routes.items() if enabled}
    boot = {u: kind for u, kind in boot.items() if u in used}
    placed, links, chains = ref.materialize(nodes, edges, levels, boot, routes, l_max)
    score = ref.verify_placement(nodes, edges, placed, links, chains, l_init, l_max, table)
    return dict(l_init=l_init, l_max=l_max, latency_ms=score["latency"],
                b1=score["b1"], b2=score["b2"],
                bootstraps=score["b1"] + score["b2"],
                depth=score["depth"], budget=score["budget"],
                utilization=score["utilization"], nodes=placed, edges=links,
                chains=chains, assignment={"input_levels": levels, "boots": boot},
                levels={u: {"in": score["l_in"][u], "out": score["l_out"][u]}
                        for u, *_ in placed})


def solve(nodes, edges, l_init, l_max=14, latency=None, time_limit=120.0,
          formulation="threshold", output_level=None, measure_lp=False,
          lp_first=True):
    started = time.perf_counter()
    m, table, outgoing, sources = build_model(
        nodes, edges, l_init, l_max, latency, formulation, output_level)
    built = time.perf_counter()
    mip_started = time.perf_counter()
    lp = m.run(time_limit, lp=True) if measure_lp or (lp_first and formulation == "threshold") else None
    binary_indices = np.asarray(m.integer, dtype=bool)
    lp_integral = (lp is not None and lp.success and
                   np.max(np.abs(lp.x[binary_indices] - np.rint(lp.x[binary_indices])),
                          initial=0.0) < 1e-7)
    used_lp = lp_first and formulation == "threshold" and lp_integral
    result = lp if used_lp else m.run(max(0.01, time_limit - (time.perf_counter() - mip_started)))
    mip_done = time.perf_counter()
    if result.x is None:
        return dict(status="infeasible" if result.status == 2 else "no_solution",
                    message=result.message, solve_seconds=mip_done - mip_started,
                    total_seconds=time.perf_counter() - started)
    boot = {}
    for u in outgoing:
        for kind in (1, 2):
            key = (f"b{kind}", u)
            if key in m.index:
                value = result.x[m.index[key]]
                if abs(value - round(value)) > 1e-5:
                    raise RuntimeError("Nonintegral bootstrap choice")
                if value > 0.5:
                    boot[u] = kind
    levels = recover_levels(nodes, edges, boot, l_init, l_max, output_level)
    sol = solution_from_decisions(nodes, edges, levels, boot, l_init, l_max, table)
    if not math.isclose(sol["latency_ms"], result.fun + m.constant, abs_tol=5e-5):
        raise RuntimeError("Recovered integer placement differs from model objective")
    bound = result.fun if used_lp else getattr(result, "mip_dual_bound", None)
    sol.update(status="optimal" if result.status == 0 else "feasible",
               formulation=formulation, message=result.message,
               lower_bound_ms=float(bound + m.constant) if bound is not None else None,
               mip_gap=0.0 if used_lp else float(getattr(result, "mip_gap", float("nan"))),
               mip_nodes=int(getattr(result, "mip_node_count", 0) or 0),
               variables=len(m.c), integer_variables=sum(m.integer),
               constraints=len(m.rhs), build_seconds=built - started,
               solve_seconds=mip_done - mip_started,
               lp_bound_ms=float(lp.fun + m.constant) if lp is not None and lp.success else None,
               total_seconds=time.perf_counter() - started,
               lp_certified=bool(used_lp), solver_calls=1 + int(lp is not None and not used_lp),
               certificate={"type": "integral_lp" if used_lp else "direct_milp",
                            "input_level": l_init})
    return sol


def relevel(nodes, edges, sol, target, l_max, table):
    # Input Identity costs zero; increasing it is absorbed by free switching.
    levels = dict(sol["assignment"]["input_levels"])
    pred = {v for _, v, _ in edges}
    for u, *_ in nodes:
        if u not in pred:
            levels[u] = target
    return solution_from_decisions(nodes, edges, levels,
                                   sol["assignment"]["boots"], target, l_max, table)


def adaptive_sweep(nodes, edges, levels=range(15), l_max=14, latency=None,
                   time_limit=120.0, formulation="threshold", output_level=None):
    """Solve plateau endpoints; certify interiors by cost monotonicity.

    F(a)>=F(k)>=F(b). If both endpoints are proved optimal and have identical
    costs, the entire interval is proved optimal. No interpolation of placements
    or unproved early stopping is used. Every inferred DAG is scored explicitly.
    """
    started = time.perf_counter()
    targets = sorted(set(levels))
    if not targets or any(not isinstance(k, int) or not 0 <= k <= l_max for k in targets):
        raise ValueError("Require nonempty valid integer input levels")
    table = db.LATENCY if latency is None else latency
    cache, intervals = {}, []

    def evaluate(k):
        if k not in cache:
            cache[k] = solve(nodes, edges, k, l_max, table, time_limit,
                             formulation=formulation, output_level=output_level)
            if cache[k]["status"] != "optimal":
                raise RuntimeError("Adaptive certification requires optimal endpoint solves")
        return cache[k]

    def visit(a, b):
        left, right = evaluate(a), evaluate(b)
        if left["latency_ms"] < right["latency_ms"] - 1e-6:
            raise RuntimeError("Cost monotonicity violated")
        if math.isclose(left["latency_ms"], right["latency_ms"], abs_tol=1e-7, rel_tol=0):
            intervals.append((a, b))
        elif b > a + 1:
            middle = (a + b) // 2
            visit(a, middle)
            visit(middle, b)

    visit(min(targets), max(targets))
    solved_keys = sorted(cache)
    records = {}
    for k in targets:
        if k in cache:
            records[k] = cache[k]
            continue
        a, b = next((a, b) for a, b in intervals if a <= k <= b)
        sol = relevel(nodes, edges, cache[a], k, l_max, table)
        if not math.isclose(sol["latency_ms"], cache[a]["latency_ms"], abs_tol=1e-7):
            raise RuntimeError("Inferred placement changed cost")
        sol.update(status="optimal", formulation=formulation, solve_seconds=0.0,
                   total_seconds=0.0, lower_bound_ms=cache[b]["lower_bound_ms"],
                   mip_gap=None, mip_nodes=0,
                   certificate={"type": "monotone_interval", "endpoints": [a, b],
                                "endpoint_cost_ms": cache[a]["latency_ms"],
                                "endpoint_lower_bound_ms": cache[b]["lower_bound_ms"]})
        records[k] = sol
    return records, dict(endpoint_solves=len(cache),
                         backend_calls=sum(s["solver_calls"] for s in cache.values()),
                         lp_certificates=sum(s["lp_certified"] for s in cache.values()),
                         solved_levels=solved_keys,
                         plateau_intervals=intervals,
                         total_seconds=time.perf_counter() - started)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--block", choices=["mlp", "attn", "combined", "all"], default="all")
    p.add_argument("--formulation", choices=["threshold", "relaxed_levels"], default="threshold")
    p.add_argument("--adaptive", action="store_true")
    p.add_argument("--output", type=Path, default=Path(__file__).parent / "results" / "new_solutions")
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for block in (["mlp", "attn", "combined"] if args.block == "all" else [args.block]):
        nodes, edges = ref.get_graph(block)
        if args.adaptive:
            sols, info = adaptive_sweep(nodes, edges, formulation=args.formulation)
        else:
            sols = {k: solve(nodes, edges, k, formulation=args.formulation) for k in range(15)}
            info = {"milp_calls": 15}
        for k, sol in sols.items():
            (args.output / f"{block}_L{k:02}.json").write_text(
                json.dumps(sol, indent=2, ensure_ascii=False, allow_nan=False), encoding="utf-8")
        print(block, info, flush=True)


if __name__ == "__main__":
    main()
