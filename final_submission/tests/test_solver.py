"""Reference regressions, structural checks and independent six-chain search."""
import itertools
import json
from pathlib import Path
import random
import unittest

import dag_builder as db
import dag_solver_example as cnn
import solver


def tiny_brute_force(nodes, edges, l_init, l_max, table):
    """Enumerate actual edge chains, including simultaneous B1 and B2.

    This does not use the MILP inequalities or the dominance reduction. Each
    outgoing edge chooses from the six allowed chains; common prefixes are
    charged once. Intended only for small regression graphs.
    """
    topo, _, pred = db._topological_order(nodes, edges)
    info = {n: (op, d) for n, op, d, _ in nodes}
    outgoing = {n: [(u, v, ct) for u, v, ct in edges if u == n] for n in topo}
    best = float("inf")

    def search(i, delivered, cost):
        nonlocal best
        if cost >= best:
            return
        if i == len(topo):
            best = min(best, cost)
            return
        u = topo[i]
        op, d = info[u]
        lin = min(delivered[(p, u)] for p in pred[u]) if pred[u] else l_init
        raw = lin - d
        if raw < 0:
            return
        base = cost + table[op](lin)
        if not outgoing[u]:
            search(i + 1, delivered, base)
            return
        ct = outgoing[u][0][2]
        options = [(raw, ())] + [(l, (f"M{l}",)) for l in range(raw)]
        for kind, cap in [(1, l_max)] + ([(2, l_max - 1)] if ct in (8, 16) else []):
            options += [(cap, (f"B{kind}",))]
            options += [(l, (f"B{kind}", f"M{l}")) for l in range(cap)]
        for combo in itertools.product(options, repeat=len(outgoing[u])):
            prefixes = {prefix[:i] for _, prefix in combo for i in range(1, len(prefix) + 1)}
            added = sum(ct * table["Bootstrap1"](0) if p == ("B1",)
                        else ct / 2 * table["Bootstrap2"](0) if p == ("B2",)
                        else 0 for p in prefixes)
            nxt = dict(delivered)
            for (_, v, _), (level, _) in zip(outgoing[u], combo):
                nxt[(u, v)] = level
            search(i + 1, nxt, base + added)

    search(0, {}, 0.0)
    return best


class PlacementTests(unittest.TestCase):
    def test_all_baselines(self):
        self.assertEqual(len(solver.baseline_results()), 45)

    def test_cnn_reference(self):
        # The CNN section has no voluntary modswitch; use the original example.
        for level, expected, count in [(14, 49.4955, 1), (10, 79.1979, 3)]:
            best, ties = cnn.solve(level, level)
            self.assertAlmostEqual(best[0], expected, places=4)
            self.assertEqual(len(best[1]), count)
            self.assertTrue(ties)

    def test_six_chain_exhaustive_oracle(self):
        rng = random.Random(317)
        for case in range(10):
            d = rng.randint(1, 3)
            ct = rng.choice([1, 8, 16])
            nodes = [("s", "Identity", 0, ""), ("a", "Work", d, ""),
                     ("b", "Work", 1, ""), ("t", "Add", 0, "")]
            edges = [("s", "a", ct), ("s", "b", ct), ("a", "t", ct), ("b", "t", ct)]
            table = {"Identity": lambda l: 0, "Add": lambda l: 0,
                     "Work": lambda l: 0.7 * l + 0.2,
                     "Bootstrap1": lambda l: 2.1, "Bootstrap2": lambda l: 2.8,
                     "Modswitch": lambda l: 0}
            level = rng.randint(0, 3)
            with self.subTest(case=case, ct=ct, level=level, d=d):
                expected = tiny_brute_force(nodes, edges, level, 3, table)
                actual = solver.solve(nodes, edges, level, 3, table)
                self.assertEqual(actual["status"], "optimal")
                self.assertAlmostEqual(actual["latency_ms"], expected, places=6)

    def test_shared_bootstrap_once(self):
        nodes = [("s", "Identity", 0, ""), ("a", "Work", 2, ""), ("b", "Work", 2, "")]
        edges = [("s", "a", 8), ("s", "b", 8)]
        table = dict(db.LATENCY, Work=lambda l: float(l))
        sol = solver.solve(nodes, edges, 0, latency=table)
        self.assertEqual((sol["b1"], sol["b2"]), (0, 4))
        boots = [n for n in sol["nodes"] if n[1] == "Bootstrap2"]
        self.assertEqual(len(boots), 1)
        self.assertEqual(sol["chains"][0]["inserted_nodes"], sol["chains"][1]["inserted_nodes"])

    def test_b1_needed_for_level14(self):
        nodes = [("s", "Identity", 0, ""), ("a", "Work", 14, "")]
        sol = solver.solve(nodes, [("s", "a", 8)], 0,
                           latency=dict(db.LATENCY, Work=lambda l: 1.0))
        self.assertEqual((sol["b1"], sol["b2"]), (8, 0))

    def test_raw_and_bootstrapped_fanout(self):
        nodes = [("s", "Identity", 0, ""), ("a", "Mul", 1, ""), ("b", "Mul", 1, "")]
        edges = [("s", "a", 8), ("s", "b", 8)]
        n, e, chains = solver.materialize(nodes, edges, {"s": 1, "a": 1, "b": 13},
                                         {"s": 2}, {("s", "a"): False, ("s", "b"): True}, 14)
        score = solver.verify_placement(nodes, edges, n, e, chains, 1)
        self.assertEqual(score["b2"], 4)
        self.assertEqual(chains[0]["chain"], [])
        self.assertEqual(chains[1]["chain"], ["B2"])

    def test_reject_inconsistent_ciphertext_fanout(self):
        n = [("s", "Identity", 0, ""), ("a", "Identity", 0, ""), ("b", "Identity", 0, "")]
        with self.assertRaises(ValueError):
            solver.solve(n, [("s", "a", 4), ("s", "b", 8)], 0)

    def test_reject_cycle_nonlinear_missing_latency(self):
        nodes = [("s", "Identity", 0, ""), ("a", "Work", 1, "")]
        with self.assertRaises(ValueError):
            solver.solve(nodes, [("s", "a", 8), ("a", "s", 8)], 0)
        with self.assertRaises(ValueError):
            solver.solve(nodes, [("s", "a", 8)], 0)
        with self.assertRaises(ValueError):
            solver.solve(nodes, [("s", "a", 8)], 0, latency=dict(db.LATENCY, Work=lambda l: l * l))

    def test_saved_required_instances(self):
        for block in ("mlp", "attn", "combined"):
            nodes, edges = solver.get_graph(block)
            for level in range(15):
                path = solver.ROOT / "results" / f"{block}_L{level:02}.json"
                with self.subTest(block=block, level=level):
                    sol = json.loads(path.read_text(encoding="utf-8"))
                    self.assertEqual(sol["status"], "optimal")
                    self.assertLessEqual(sol["mip_gap"], 1e-8)
                    score = solver.verify_placement(nodes, edges, sol["nodes"], sol["edges"],
                                                     sol["chains"], level)
                    self.assertAlmostEqual(score["latency"], sol["latency_ms"], places=6)
                    self.assertAlmostEqual(sol["latency_ms"], sol["lower_bound_ms"], places=5)
                    baseline = db.evaluate_dag(*solver.get_baseline(block), level, 14)
                    self.assertLess(sol["latency_ms"], baseline["latency"])

    def test_optimal_latency_monotone(self):
        for block in ("mlp", "attn", "combined"):
            values = [json.loads((solver.ROOT / "results" / f"{block}_L{l:02}.json").read_text(encoding="utf-8"))
                      ["latency_ms"] for l in range(15)]
            self.assertTrue(all(a + 1e-5 >= b for a, b in zip(values, values[1:])))


if __name__ == "__main__":
    unittest.main(verbosity=2)
