"""Diamond Decision Index (DDI): reference implementation of chapters/06-ddi.tex.

Every function maps to an equation label in the chapter:
    normalize_target   eq:ddi-norm   (target-based normalization, benefit and cost)
    normalize_ordinal  sec:ddi-normalization (level / m)
    c4_score           eq:ddi-c4     (environmental evidence shrinkage toward the worse value, V2 RT-07)
    gate               eq:ddi-gate   (minimum-requirement gates, applied before aggregation)
    ddi                eq:ddi        (weighted sum)
    ddi_interval       eq:ddi-interval
    break_even_weight  sec:ddi-v2-plan (one-at-a-time sensitivity, proportional rescaling)
    rank_acceptability Monte Carlo over weights (SMAA-style first-rank acceptability)
    first_rank_by_group  pooled first-rank acceptability per category (natural vs lab-grown)

Standard library only. All inputs used in the report are ILLUSTRATIVE (data/scenarios/), not market data.
"""
import json
import random
from pathlib import Path

CRITERIA = ["C1", "C2", "C3", "C4", "C5", "C6"]
CRITERION_NAMES = {
    "C1": "Purchase cost",
    "C2": "Physical quality",
    "C3": "Certification and traceability",
    "C4": "Environmental evidence",
    "C5": "Audience acceptance",
    "C6": "Economic uncertainty and resale",
}
ROOT = Path(__file__).resolve().parents[2]
SCENARIO_FILE = ROOT / "data" / "scenarios" / "ddi_illustrative.json"


def clip(z):
    """clip(z) = min{1, max{0, z}}"""
    return min(1.0, max(0.0, z))


def normalize_target(x, low, high, cost=False):
    """eq:ddi-norm. Benefit: (x - L)/(U - L). Cost: (U - x)/(U - L), where U is the worst level."""
    if high <= low:
        raise ValueError("anchors must satisfy U > L")
    return clip((high - x) / (high - low)) if cost else clip((x - low) / (high - low))


def normalize_ordinal(level, levels_max):
    """Ordinal level 0..m mapped to level/m (m must be positive)."""
    if levels_max <= 0:
        raise ValueError("levels_max must be positive")
    if not 0 <= level <= levels_max:
        raise ValueError("ordinal level out of range")
    return level / levels_max


def c4_score(footprint_score, evidence_grade, default_score):
    """eq:ddi-c4 (V2 revision, RT-07): shrink toward the WORSE of the claimed and default scores.

        v4 = s * v_tilde + (1 - s) * min(v_tilde, v_default),   s = e/3,  e in {0,1,2,3}

    Why: shrinking toward v_default alone meant that, whenever v_tilde < v_default, stronger
    evidence LOWERED the score, so withholding evidence paid off. With the min() floor:
      * v4 is non-decreasing in e (v4 = floor + s * (v_tilde - floor), and v_tilde - floor >= 0);
      * v4 never exceeds v_tilde (it is a convex combination of v_tilde and a value <= v_tilde);
      * if v_tilde >= v_default the formula is identical to the V1 equation;
        if v_tilde < v_default the score is v_tilde for every e (a bad footprint is not hidden).
    Both scores must lie in [0, 1].
    """
    if evidence_grade not in (0, 1, 2, 3):
        raise ValueError("evidence grade must be 0..3")
    if not 0.0 <= footprint_score <= 1.0:
        raise ValueError("footprint score must lie in [0, 1]")
    if not 0.0 <= default_score <= 1.0:
        raise ValueError("default score must lie in [0, 1]")
    s = evidence_grade / 3
    return s * footprint_score + (1 - s) * min(footprint_score, default_score)


def check_weights(weights):
    if any(w < 0 for w in weights.values()):
        raise ValueError("weights must be non-negative")
    if abs(sum(weights[k] for k in CRITERIA) - 1.0) > 1e-9:
        raise ValueError("weights must sum to 1")


def gate(scores, thresholds):
    """eq:ddi-gate. Returns (feasible alternatives, {excluded alternative: first failing criterion})."""
    feasible, excluded = [], {}
    for a, v in scores.items():
        failing = [k for k, tau in thresholds.items() if v[k] < tau - 1e-12]
        if failing:
            excluded[a] = failing[0]
        else:
            feasible.append(a)
    return feasible, excluded


def ddi(score, weights):
    """eq:ddi: sum_k w_k v_k for one alternative."""
    check_weights(weights)
    return sum(weights[k] * score[k] for k in CRITERIA)


def ddi_interval(score_lo, score_hi, weights):
    """eq:ddi-interval: bounds from the less and more favourable ends of the inputs."""
    return ddi(score_lo, weights), ddi(score_hi, weights)


def rescale(weights, k, new_wk):
    """Set w_k = new_wk and rescale the other weights proportionally so they still sum to 1.

    Requires 0 <= new_wk <= 1. Equal-split fallback: if the other weights sum to 0 (w_k = 1),
    there are no proportions to preserve, so the remaining 1 - new_wk is split equally among
    the other criteria.
    """
    if not 0.0 <= new_wk <= 1.0:
        raise ValueError("new weight must lie in [0, 1]")
    rest = 1.0 - weights[k]
    out = {}
    for j in CRITERIA:
        if j == k:
            out[j] = new_wk
        else:
            out[j] = (weights[j] / rest) * (1.0 - new_wk) if rest > 0 else (1.0 - new_wk) / (len(CRITERIA) - 1)
    return out


def break_even_weight(score_a, score_b, weights, k):
    """Weight t on criterion k (others rescaled proportionally) at which DDI(a) = DDI(b).

    DDI_x(t) = t v_xk + (1 - t) S_x, with S_x = sum_{j != k} w_j/(1 - w_k) v_xj.
    Returns t in [0, 1], or None if the two lines don't cross inside [0, 1].
    """
    rest = 1.0 - weights[k]
    if rest <= 0:
        return None
    s_a = sum(weights[j] / rest * score_a[j] for j in CRITERIA if j != k)
    s_b = sum(weights[j] / rest * score_b[j] for j in CRITERIA if j != k)
    denom = (score_a[k] - s_a) - (score_b[k] - s_b)
    if abs(denom) < 1e-12:
        return None
    t = (s_b - s_a) / denom
    return t if 0.0 <= t <= 1.0 else None


def oat_effects(scores, weights, a, b, delta=0.10):
    """One-at-a-time: change in DDI(a) - DDI(b) when w_k moves by -delta/+delta (proportional rescaling)."""
    base = ddi(scores[a], weights) - ddi(scores[b], weights)
    effects = {}
    for k in CRITERIA:
        lo_w = rescale(weights, k, max(0.0, weights[k] - delta))
        hi_w = rescale(weights, k, min(1.0, weights[k] + delta))
        effects[k] = (ddi(scores[a], lo_w) - ddi(scores[b], lo_w) - base,
                      ddi(scores[a], hi_w) - ddi(scores[b], hi_w) - base)
    return base, effects


def sample_weights(weights, concentration, rng):
    """Dirichlet sample centred on `weights` (alpha_k = concentration * w_k), via gamma variates."""
    draws = {k: rng.gammavariate(max(concentration * weights[k], 1e-6), 1.0) for k in CRITERIA}
    total = sum(draws.values())
    return {k: draws[k] / total for k in CRITERIA}


def rank_acceptability(scores, weights, n=4000, concentration=50.0, seed=20261128, tol=1e-12):
    """Share of weight samples in which each alternative ranks first (feasible alternatives only).

    Ties share the first rank equally. (V2 defect fix: max() credited the first-listed of two tied
    alternatives every time, so identical alternatives received 100 % and 0 %.)
    """
    rng = random.Random(seed)
    wins = {a: 0.0 for a in scores}
    for _ in range(n):
        w = sample_weights(weights, concentration, rng)
        values = {a: ddi(scores[a], w) for a in scores}
        top = max(values.values())
        leaders = [a for a, v in values.items() if v >= top - tol]
        for a in leaders:
            wins[a] += 1.0 / len(leaders)
    return {a: wins[a] / n for a in scores}


def first_rank_by_group(acc, groups):
    """Pool first-rank acceptability by category, e.g. {"natural": [a1, a2], "lab-grown": [a3, a4, a5]}.

    `acc` is the output of rank_acceptability (feasible alternatives only). Group members that
    are absent from `acc` (excluded by a gate) contribute 0. Every alternative in `acc` must
    belong to exactly one group, so the pooled shares sum to the same total as `acc` (1).
    """
    owner = {}
    for g, members in groups.items():
        for a in members:
            if a in owner:
                raise ValueError(f"alternative {a} is in more than one group")
            owner[a] = g
    missing = [a for a in acc if a not in owner]
    if missing:
        raise ValueError(f"alternatives not assigned to any group: {missing}")
    return {g: sum(acc.get(a, 0.0) for a in members) for g, members in groups.items()}


# ---------------------------------------------------------------- scenario handling
def load_scenarios(path=SCENARIO_FILE):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def raw_inputs(spec, scenario):
    """Baseline raw inputs with the scenario's overrides applied ({alt: {criterion: value}})."""
    base = {a: dict(v) for a, v in spec["baseline_inputs"].items()}
    for a, changes in spec["scenarios"][scenario].get("overrides", {}).items():
        base[a].update(changes)
    return base


def score_alternatives(spec, scenario):
    """Normalized scores v_k(a | s) for every alternative in a scenario."""
    anchors = spec["anchors"]
    inputs = raw_inputs(spec, scenario)
    # D67 / INC-20261128-01: the C4 default must be a pessimistic floor, otherwise silence can pay.
    floor = anchors["C4"]["default_score"]
    lowest = min(x["C4_footprint_score"] for x in inputs.values())
    if floor > lowest:
        raise ValueError(f"C4 default_score {floor} must not exceed the lowest footprint score {lowest}")
    out = {}
    for a, x in raw_inputs(spec, scenario).items():
        out[a] = {
            "C1": normalize_target(x["C1"], anchors["C1"]["ideal"], anchors["C1"]["worst"], cost=True),
            "C2": normalize_ordinal(x["C2"], anchors["C2"]["levels_max"]),
            "C3": normalize_ordinal(x["C3"], anchors["C3"]["levels_max"]),
            "C4": c4_score(x["C4_footprint_score"], x["C4_evidence_grade"], anchors["C4"]["default_score"]),
            "C5": normalize_target(x["C5"], anchors["C5"]["low"], anchors["C5"]["high"]),
            "C6": normalize_target(x["C6"], anchors["C6"]["low"], anchors["C6"]["high"]),
        }
    return out


def evaluate(spec, scenario, profile):
    """Gate, then score and rank. Returns (ranking [(alt, ddi)], excluded {alt: criterion})."""
    scores = score_alternatives(spec, scenario)
    thresholds = spec["scenarios"][scenario].get("gates", spec["gates"])
    feasible, excluded = gate(scores, thresholds)
    weights = spec["profiles"][profile]
    ranking = sorted(((a, ddi(scores[a], weights)) for a in feasible), key=lambda t: -t[1])
    return ranking, excluded


if __name__ == "__main__":
    spec = load_scenarios()
    for s in spec["scenarios"]:
        for p in spec["profiles"]:
            ranking, excluded = evaluate(spec, s, p)
            print(s, p, [(a, round(v, 3)) for a, v in ranking], excluded or "")
