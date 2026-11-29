"""Regression tests for the DDI reference implementation (scripts/ddi/ddi_model.py) against chapters/06-ddi.tex.

STAGED PROPOSAL: install as tests/test_ddi.py (tests/ is protected). Run:  py -m unittest discover -s tests -v
"""
import copy
import inspect
import random
import sys
import unittest
from pathlib import Path

# Parent of parent: this file is meant to live at <repo>/tests/test_ddi.py, so parents[1] is the repo root.
# (It does NOT resolve correctly from the staging location proposals/v2/tests/; install it first.)
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "ddi"))
import ddi_model as m     # noqa: E402
import ddi_numbers as dn  # noqa: E402

W = {"C1": 0.35, "C2": 0.20, "C3": 0.10, "C4": 0.10, "C5": 0.15, "C6": 0.10}


class TestEquations(unittest.TestCase):
    def test_normalization_benefit_cost_and_clip(self):
        self.assertAlmostEqual(m.normalize_target(0.55, 0.2, 0.9), 0.5)
        self.assertAlmostEqual(m.normalize_target(70, 20, 120, cost=True), 0.5)
        self.assertEqual(m.normalize_target(200, 20, 120, cost=True), 0.0)
        self.assertEqual(m.normalize_target(-1, 0, 1), 0.0)
        with self.assertRaises(ValueError):
            m.normalize_target(1, 2, 2)

    def test_ordinal(self):
        self.assertEqual(m.normalize_ordinal(1, 4), 0.25)
        with self.assertRaises(ValueError):
            m.normalize_ordinal(5, 4)
        for bad_max in (0, -1):
            with self.assertRaises(ValueError):
                m.normalize_ordinal(0, bad_max)

    def test_c4_shrinkage(self):
        self.assertAlmostEqual(m.c4_score(0.9, 3, 0.3), 0.9)    # full evidence: claimed score
        self.assertAlmostEqual(m.c4_score(0.9, 0, 0.3), 0.3)    # no evidence: default
        self.assertAlmostEqual(m.c4_score(0.9, 1, 0.3), 0.5)    # 1/3 * 0.9 + 2/3 * 0.3

    def test_c4_monotone_in_evidence_and_never_above_claim(self):
        """Regression (RT-07): more evidence must never lower C4, whether the claim is below or above v°."""
        for v_tilde in (0.0, 0.1, 0.2, 0.3, 0.6, 0.9, 1.0):
            vals = [m.c4_score(v_tilde, e, 0.3) for e in (0, 1, 2, 3)]
            for lo, hi in zip(vals, vals[1:]):
                self.assertLessEqual(lo, hi + 1e-12, f"v_tilde={v_tilde}: {vals}")
            for v in vals:
                self.assertLessEqual(v, v_tilde + 1e-12, f"v_tilde={v_tilde}: {vals}")
        # Below the default, the claim is the score at every evidence grade (nothing to gain by hiding).
        for e in (0, 1, 2, 3):
            self.assertAlmostEqual(m.c4_score(0.1, e, 0.3), 0.1)

    def test_c4_inputs_validated(self):
        for args in ((1.2, 1, 0.3), (-0.1, 1, 0.3), (0.5, 1, 1.5), (0.5, 1, -0.1), (0.5, 4, 0.3)):
            with self.assertRaises(ValueError, msg=str(args)):
                m.c4_score(*args)

    def test_weights_validated(self):
        with self.assertRaises(ValueError):
            m.ddi({k: 1 for k in m.CRITERIA}, {**W, "C1": 0.5})
        with self.assertRaises(ValueError):
            m.ddi({k: 1 for k in m.CRITERIA}, {**W, "C1": -0.1, "C2": 0.65})

    def test_weighted_sum_and_bounds(self):
        self.assertAlmostEqual(m.ddi({k: 1.0 for k in m.CRITERIA}, W), 1.0)
        self.assertAlmostEqual(m.ddi({k: 0.0 for k in m.CRITERIA}, W), 0.0)
        lo, hi = m.ddi_interval({k: 0.2 for k in m.CRITERIA}, {k: 0.6 for k in m.CRITERIA}, W)
        self.assertAlmostEqual(lo, 0.2)
        self.assertAlmostEqual(hi, 0.6)

    def test_gate_excludes_not_zeroes(self):
        scores = {"a": {**{k: 0.9 for k in m.CRITERIA}, "C3": 0.0}, "b": {k: 0.5 for k in m.CRITERIA}}
        feasible, excluded = m.gate(scores, {"C3": 0.25})
        self.assertEqual(feasible, ["b"])
        self.assertEqual(excluded, {"a": "C3"})

    def test_target_normalization_is_set_independent(self):
        """Adding or removing alternatives must not change anyone else's scores (sec:ddi-normalization)."""
        spec = m.load_scenarios()
        base = m.score_alternatives(spec, "S0")
        reduced = copy.deepcopy(spec)
        del reduced["baseline_inputs"]["a5"]
        extended = copy.deepcopy(spec)
        extended["baseline_inputs"]["a9"] = {"C1": 5, "C2": 4, "C3": 4, "C4_footprint_score": 1.0,
                                             "C4_evidence_grade": 3, "C5": 0.99, "C6": 0.9}
        for variant in (reduced, extended):
            scores = m.score_alternatives(variant, "S0")
            for a in ("a1", "a2", "a3", "a4"):
                self.assertEqual(scores[a], base[a], a)


class TestSensitivity(unittest.TestCase):
    def test_rescale_keeps_sum_and_proportions(self):
        r = m.rescale(W, "C1", 0.5)
        self.assertAlmostEqual(sum(r.values()), 1.0)
        self.assertAlmostEqual(r["C2"] / r["C3"], W["C2"] / W["C3"])

    def test_rescale_equal_split_when_rest_is_zero(self):
        only_c1 = {k: (1.0 if k == "C1" else 0.0) for k in m.CRITERIA}
        r = m.rescale(only_c1, "C1", 0.4)
        self.assertAlmostEqual(r["C1"], 0.4)
        for k in m.CRITERIA[1:]:
            self.assertAlmostEqual(r[k], 0.6 / 5)
        self.assertAlmostEqual(sum(r.values()), 1.0)

    def test_rescale_validates_new_weight(self):
        for bad in (-0.01, 1.01):
            with self.assertRaises(ValueError):
                m.rescale(W, "C1", bad)

    def test_break_even_weight_is_a_tie(self):
        a = {"C1": 1.0, "C2": 0.0, "C3": 0.0, "C4": 0.0, "C5": 0.0, "C6": 0.0}
        b = {"C1": 0.0, "C2": 1.0, "C3": 1.0, "C4": 1.0, "C5": 1.0, "C6": 1.0}
        t = m.break_even_weight(a, b, W, "C1")
        self.assertIsNotNone(t)
        w_t = m.rescale(W, "C1", t)
        self.assertAlmostEqual(m.ddi(a, w_t), m.ddi(b, w_t))

    def test_break_even_weight_none_branches(self):
        x = {k: 0.5 for k in m.CRITERIA}
        only_c1 = {k: (1.0 if k == "C1" else 0.0) for k in m.CRITERIA}
        self.assertIsNone(m.break_even_weight(x, {**x, "C1": 0.1}, only_c1, "C1"))   # rest = 0
        self.assertIsNone(m.break_even_weight(x, dict(x), W, "C1"))                  # parallel lines
        a = {**{k: 0.5 for k in m.CRITERIA}, "C1": 1.0}
        b = {**{k: 0.4 for k in m.CRITERIA}, "C1": 0.0}
        self.assertIsNone(m.break_even_weight(a, b, W, "C1"))                        # crossing at t < 0

    def test_oat_effects_symmetric_and_linear(self):
        """D(t) is linear in t, so (unclipped) -delta and +delta effects are opposite and scale with delta."""
        scores = m.score_alternatives(m.load_scenarios(), "S0")
        _, e10 = m.oat_effects(scores, W, "a5", "a2", delta=0.10)   # min weight in W is 0.10: no clipping
        _, e05 = m.oat_effects(scores, W, "a5", "a2", delta=0.05)
        for k in m.CRITERIA:
            self.assertAlmostEqual(e10[k][0], -e10[k][1], places=12, msg=k)
            self.assertAlmostEqual(e10[k][0], 2 * e05[k][0], places=12, msg=k)
            self.assertAlmostEqual(e10[k][1], 2 * e05[k][1], places=12, msg=k)

    def test_sample_weights_non_negative_and_sum_to_one(self):
        rng = random.Random(7)
        for _ in range(500):
            w = m.sample_weights(W, 50.0, rng)
            self.assertEqual(set(w), set(m.CRITERIA))
            self.assertTrue(all(v >= 0.0 for v in w.values()), w)
            self.assertAlmostEqual(sum(w.values()), 1.0)

    def test_rank_acceptability_reproducible_and_sums_to_one(self):
        spec = m.load_scenarios()
        scores = m.score_alternatives(spec, "S0")
        r1 = m.rank_acceptability(scores, W, n=500)
        r2 = m.rank_acceptability(scores, W, n=500)
        self.assertEqual(r1, r2)
        self.assertAlmostEqual(sum(r1.values()), 1.0)

    def test_rank_acceptability_default_matches_chapter(self):
        self.assertEqual(inspect.signature(m.rank_acceptability).parameters["n"].default, 4000)
        self.assertEqual(dn.ACC_N, 4000)

    def test_ties_share_first_rank(self):
        """Regression (V2): identical alternatives must split first-rank acceptability, not 100/0."""
        same = {k: 0.5 for k in m.CRITERIA}
        r = m.rank_acceptability({"x": dict(same), "y": dict(same)}, W, n=200)
        self.assertAlmostEqual(r["x"], 0.5)
        self.assertAlmostEqual(r["y"], 0.5)

    def test_first_rank_by_group_sums_to_one(self):
        spec = m.load_scenarios()
        for p in spec["profiles"]:
            acc = dn.acceptability(spec, "S0", p, n=300)
            pooled = m.first_rank_by_group(acc, spec["groups"])
            self.assertEqual(set(pooled), set(spec["groups"]))
            self.assertAlmostEqual(sum(pooled.values()), 1.0, msg=p)

    def test_first_rank_by_group_rejects_bad_groups(self):
        acc = {"x": 0.5, "y": 0.5}
        with self.assertRaises(ValueError):
            m.first_rank_by_group(acc, {"g": ["x"]})                 # y not assigned
        with self.assertRaises(ValueError):
            m.first_rank_by_group(acc, {"g": ["x", "y"], "h": ["y"]})  # y in two groups

    def test_tornado_skips_when_all_alternatives_tie(self):
        spec = copy.deepcopy(m.load_scenarios())
        for a in spec["baseline_inputs"]:
            spec["baseline_inputs"][a] = dict(spec["baseline_inputs"]["a3"])
        self.assertIsNone(dn.tornado_pair(spec))
        self.assertIsNone(dn.tornado_data(spec))
        self.assertEqual(dn.compute_numbers(spec)["ddiGiftGap"], "n/a")


class TestScenarioData(unittest.TestCase):
    def setUp(self):
        self.spec = m.load_scenarios()

    def test_marked_illustrative(self):
        self.assertIn("ILLUSTRATIVE", self.spec["status"])

    def test_profiles_match_chapter_table_and_sum_to_one(self):
        tex = (ROOT / "chapters" / "06-ddi.tex").read_text(encoding="utf-8")
        for name, w in self.spec["profiles"].items():
            self.assertAlmostEqual(sum(w.values()), 1.0, msg=name)
            row = " & ".join(f"{w[k]:.2f}" for k in m.CRITERIA)
            self.assertIn(row, tex, msg=f"profile {name} differs from tab:ddi-profiles")

    def test_scores_in_unit_interval(self):
        for s in self.spec["scenarios"]:
            for a, v in m.score_alternatives(self.spec, s).items():
                for k, x in v.items():
                    self.assertTrue(0.0 <= x <= 1.0, f"{s} {a} {k} = {x}")

    def test_groups_partition_alternatives(self):
        members = [a for g in self.spec["groups"].values() for a in g]
        self.assertEqual(sorted(members), sorted(self.spec["alternatives"]))

    def test_c4_footprint_equal_across_alternatives(self):
        """RT-14: ch. 4 says category-level climate claims aren't meaningful, so the claimed footprint is equal."""
        fps = {x["C4_footprint_score"] for x in self.spec["baseline_inputs"].values()}
        self.assertEqual(fps, {0.5})

    def test_a5_is_a4_with_verified_traceability(self):
        a4, a5 = self.spec["baseline_inputs"]["a4"], self.spec["baseline_inputs"]["a5"]
        self.assertEqual(a5["C3"], 4)
        self.assertEqual(a5["C4_evidence_grade"], 3)
        # V2 Detector N1 (data/scenarios/README.md): a5 carries the same relative
        # traceability premium over a4 as a2 over a1, so C1 differs by that ratio.
        a1, a2 = self.spec["baseline_inputs"]["a1"], self.spec["baseline_inputs"]["a2"]
        self.assertAlmostEqual(a5["C1"] / a4["C1"], a2["C1"] / a1["C1"], places=9)
        for k in a4:
            if k not in ("C1", "C3", "C4_evidence_grade"):
                self.assertEqual(a5[k], a4[k], k)

    def test_s3_stricter_gate_excludes_a1(self):
        """S3 keeps a1 at L1 (0.25) under the L2 gate (0.5): a1 is excluded, not scored.
        (Supersedes the earlier expectation that S3 excluded nothing.)"""
        for p in self.spec["profiles"]:
            ranking, excluded = m.evaluate(self.spec, "S3", p)
            self.assertEqual(excluded, {"a1": "C3"}, p)
            self.assertNotIn("a1", dict(ranking), p)

    def test_baseline_gate_excludes_nothing(self):
        _, excluded = m.evaluate(self.spec, "S0", "Value-focused gift buyer")
        self.assertEqual(excluded, {})

    def test_l2_gate_excludes_level_one(self):
        scores = m.score_alternatives(self.spec, "S0")          # a1 is at L1 in the baseline
        _, excluded = m.gate(scores, {"C3": 0.5})
        self.assertEqual(excluded, {"a1": "C3"})


class TestNumberMacros(unittest.TestCase):
    """RT-19: every number the chapter quotes comes from graphs/ddi-numbers.tex, which must be fresh."""

    def test_macros_match_fresh_computation(self):
        path = ROOT / "graphs" / "ddi-numbers.tex"
        self.assertTrue(path.exists(), "graphs/ddi-numbers.tex missing: run py scripts/graphs/ddi_analysis.py")
        on_disk = dn.parse_macros(path.read_text(encoding="utf-8"))
        fresh = dn.compute_numbers(m.load_scenarios())
        self.assertEqual(set(on_disk), set(fresh), "macro set differs: regenerate graphs/ddi-numbers.tex")
        for name, value in fresh.items():
            self.assertEqual(on_disk[name], value, f"\\{name} is stale: regenerate graphs/ddi-numbers.tex")

    def test_macro_names_letters_only(self):
        for name in dn.compute_numbers(m.load_scenarios()):
            self.assertRegex(name, r"^ddi[A-Za-z]+$")


if __name__ == "__main__":
    unittest.main()
