"""Check the audit formulation against enumeration and delivered certificates."""
import csv
import hashlib
import json
import unittest

import audit_results as audit
import dag_builder as db
from test_solver import tiny_brute_force


class AuditTests(unittest.TestCase):
    def test_tabulated_model_against_six_chain_enumeration(self):
        # Independent enumeration covers optional B1/B2 coactivation and sharing.
        for ct, level, d in [(8, 0, 2), (1, 1, 3), (16, 2, 1)]:
            nodes = [("s", "Identity", 0, ""), ("a", "Work", d, ""),
                     ("b", "Work", 1, ""), ("t", "Add", 0, "")]
            edges = [("s", "a", ct), ("s", "b", ct), ("a", "t", ct), ("b", "t", ct)]
            table = {"Identity": lambda l: 0, "Add": lambda l: 0,
                     "Work": lambda l: .7*l+.2,
                     "Bootstrap1": lambda l: 2.1, "Bootstrap2": lambda l: 2.8,
                     "Modswitch": lambda l: 0}
            with self.subTest(ct=ct, input=level, cost=d):
                expected = tiny_brute_force(nodes, edges, level, 3, table)
                actual = audit.discrete_optimum(nodes, edges, level, 3, table)
                self.assertEqual(actual["status"], "optimal")
                self.assertAlmostEqual(expected, actual["latency_ms"], places=6)

    def test_cost_decomposition_for_every_placement(self):
        for block in audit.BLOCKS:
            for level in range(15):
                saved = json.loads((audit.ROOT / "results" / f"{block}_L{level:02}.json").read_text(encoding="utf-8"))
                with self.subTest(block=block, input=level):
                    totals, detail = audit.decomposition(saved)
                    self.assertEqual(len(detail), len(saved["nodes"]))
                    self.assertAlmostEqual(totals["total_ms"], saved["latency_ms"], places=6)
                    self.assertEqual(totals["modswitch_ms"], 0)
                    self.assertAlmostEqual(totals["bootstrap1_ms"], saved["b1"] * db.LATENCY["Bootstrap1"](0))
                    self.assertAlmostEqual(totals["bootstrap2_ms"], saved["b2"] * db.LATENCY["Bootstrap2"](0))

    def test_delivered_formulation_cross_check(self):
        with (audit.ROOT / "results/audit/independent_certificates.csv").open(encoding="utf-8") as f:
            certs = list(csv.DictReader(f))
        self.assertEqual({(r["block"], int(r["l_init"])) for r in certs},
                         {(b, l) for b in audit.BLOCKS for l in range(15)})
        self.assertEqual(len(certs), 45)
        for row in certs:
            saved = json.loads((audit.ROOT / "results" / f"{row['block']}_L{int(row['l_init']):02}.json").read_text(encoding="utf-8"))
            self.assertEqual(row["status"], "optimal")
            self.assertLess(float(row["mip_gap"]), 1e-8)
            self.assertAlmostEqual(float(row["latency_ms"]), saved["latency_ms"], places=5)
            self.assertAlmostEqual(float(row["latency_ms"]), float(row["lower_bound_ms"]), places=5)
        manifest = json.loads((audit.ROOT / "results/audit/manifest.json").read_text(encoding="utf-8"))
        for file, digest in manifest["source_sha256"].items():
            self.assertEqual(hashlib.sha256((audit.ROOT / file).read_bytes()).hexdigest(), digest)


if __name__ == "__main__":
    unittest.main(verbosity=2)
