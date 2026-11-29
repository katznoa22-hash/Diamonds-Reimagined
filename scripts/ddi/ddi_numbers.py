"""Numbers quoted by chapters/06-ddi.tex, computed from the DDI model (RT-19).

Single source of truth for every figure-adjacent number in the chapter: scripts/graphs/ddi_analysis.py
calls write_macros() to produce graphs/ddi-numbers.tex, and tests/test_ddi.py calls compute_numbers()
to check that file against a fresh computation. Standard library only (no matplotlib), so the test
can import it. All inputs are ILLUSTRATIVE (data/scenarios/), not market data.
"""
import re

import ddi_model as m

GIFT = "Value-focused gift buyer"
ACC_N = 4000                  # Dirichlet samples for rank acceptability (chapter: N = 4000)
TORNADO_DELTA = 0.10          # one-at-a-time weight change (10 points)

PROFILE_CODE = {
    "Value-focused gift buyer": "Gift",
    "Symbolic engagement buyer": "Symbolic",
    "Sustainability-focused buyer": "Sustain",
    "Investment-motivated buyer": "Invest",
    "Mass-market retailer": "Retail",
    "Verified-sourcing jeweller": "Jeweller",
}
GROUP_CODE = {"Natural": "Natural", "Laboratory-grown": "Lab"}
DIGITS = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
MACRO_NAME = re.compile(r"ddi[A-Za-z]+")


def _spell(prefix, ident):
    """'a3' -> 'AThree', 'S0' -> 'SZero', 'C1' -> 'COne' (macro names may contain letters only)."""
    return prefix + "".join(DIGITS[int(d)] for d in ident[1:])


def alt_code(a):
    return _spell("A", a)


def scenario_code(s):
    return _spell("S", s)


def criterion_code(k):
    return _spell("C", k)


def alt_tex(a):
    return f"\\ensuremath{{a_{{{a[1:]}}}}}"


def fmt2(x):
    return f"{x:.2f}"


def fmt3(x):
    return f"{x:.3f}"


def signed3(x):
    return f"\\ensuremath{{{x:+.3f}}}"


def pct(x):
    return f"{100 * x:.0f}\\%"


def group_of(spec):
    return {a: g for g, members in spec["groups"].items() for a in members}


def leaders(ranking, tol=1e-12):
    """All alternatives tied for first place in an evaluate() ranking."""
    if not ranking:
        return []
    top = ranking[0][1]
    return [a for a, v in ranking if v >= top - tol]


def acceptability(spec, scenario, profile, n=ACC_N):
    """First-rank acceptability over the alternatives that pass the scenario's gates."""
    scores = m.score_alternatives(spec, scenario)
    feasible, _ = m.gate(scores, spec["scenarios"][scenario].get("gates", spec["gates"]))
    return m.rank_acceptability({a: scores[a] for a in feasible}, spec["profiles"][profile], n=n)


def tornado_pair(spec, profile=GIFT, scenario="S0"):
    """(leader, rival) for the sensitivity comparison, or None if there is nothing to compare.

    The rival is the best-ranked feasible alternative whose scores differ from the leader's and that
    belongs to the other category (natural vs laboratory-grown). If there is none, it is the
    best-ranked alternative whose scores differ. None means all feasible alternatives are tied.
    """
    ranking, _ = m.evaluate(spec, scenario, profile)
    if not ranking:
        return None
    scores = m.score_alternatives(spec, scenario)
    owner = group_of(spec)
    a = ranking[0][0]
    differing = [alt for alt, _ in ranking[1:] if scores[alt] != scores[a]]
    other_group = [alt for alt in differing if owner.get(alt) != owner.get(a)]
    b = next(iter(other_group), next(iter(differing), None))
    return None if b is None else (a, b)


def tornado_data(spec, profile=GIFT, scenario="S0", delta=TORNADO_DELTA):
    """One-at-a-time effects plus the weight range actually used per criterion (after clipping)."""
    pair = tornado_pair(spec, profile, scenario)
    if pair is None:
        return None
    a, b = pair
    w = spec["profiles"][profile]
    scores = m.score_alternatives(spec, scenario)
    base, effects = m.oat_effects(scores, w, a, b, delta=delta)
    ranges = {k: (max(0.0, w[k] - delta), min(1.0, w[k] + delta)) for k in m.CRITERIA}
    return {"a": a, "b": b, "base": base, "effects": effects, "ranges": ranges, "delta": delta,
            "weights": w, "scores": scores}


def compute_numbers(spec):
    """{macro name (without backslash): replacement text} for graphs/ddi-numbers.tex, in file order."""
    out = {}
    alts = list(spec["alternatives"])
    groups = spec["groups"]
    for g in groups:
        if g not in GROUP_CODE:
            raise KeyError(f"no macro code for group {g!r}")

    # Baseline S0: DDI of every alternative per profile, and the leader(s).
    for p in spec["profiles"]:
        pc = PROFILE_CODE[p]
        ranking, excluded = m.evaluate(spec, "S0", p)
        values = dict(ranking)
        for a in alts:
            out[f"ddi{pc}{alt_code(a)}"] = "excluded" if a in excluded else fmt2(values[a])
        lead = leaders(ranking)
        out[f"ddi{pc}Leader"] = ", ".join(alt_tex(a) for a in lead) if lead else "none"
        out[f"ddi{pc}LeaderValue"] = fmt2(ranking[0][1]) if ranking else "n/a"

    # Gift buyer: gap between leader and rival, break-even C1 weight, tornado C1 effect.
    t = tornado_data(spec, GIFT, "S0")
    if t is None:
        for name in ("GiftGapLeader", "GiftGapRival", "GiftGap", "GiftBreakEvenCOne", "TornadoCOneDown",
                     "TornadoCOneUp", "TornadoCOneDownAbs", "TornadoCOneUpAbs", "TornadoCOneLowWeight",
                     "TornadoCOneHighWeight", "TornadoTop", "TornadoTopSwing", "TornadoSecond",
                     "TornadoSecondSwing"):
            out[f"ddi{name}"] = "n/a"
    else:
        a, b = t["a"], t["b"]
        out["ddiGiftGapLeader"] = alt_tex(a)
        out["ddiGiftGapRival"] = alt_tex(b)
        out["ddiGiftGap"] = fmt3(t["base"])
        be = m.break_even_weight(t["scores"][a], t["scores"][b], t["weights"], "C1")
        out["ddiGiftBreakEvenCOne"] = "none" if be is None else fmt2(be)
        down, up = t["effects"]["C1"]
        lo_w, hi_w = t["ranges"]["C1"]
        out["ddiTornadoCOneDown"] = signed3(down)
        out["ddiTornadoCOneUp"] = signed3(up)
        out["ddiTornadoCOneDownAbs"] = fmt3(abs(down))
        out["ddiTornadoCOneUpAbs"] = fmt3(abs(up))
        out["ddiTornadoCOneLowWeight"] = fmt2(lo_w)
        out["ddiTornadoCOneHighWeight"] = fmt2(hi_w)
        # Criterion ranking by largest absolute OAT swing (RT3-01: never typed by hand).
        swing = {k: max(abs(d), abs(u)) for k, (d, u) in t["effects"].items()}
        order = sorted(swing, key=lambda k: -swing[k])
        out["ddiTornadoTop"] = f"$C_{{{order[0][1:]}}}$"
        # 4 decimals so a near-tie stays visible (RT4-02).
        out["ddiTornadoTopSwing"] = f"{swing[order[0]]:.4f}"
        out["ddiTornadoSecond"] = f"$C_{{{order[1][1:]}}}$"
        out["ddiTornadoSecondSwing"] = f"{swing[order[1]]:.4f}"

    # Robustness: first-rank acceptability per alternative and pooled per category (S0).
    out["ddiAccSamples"] = f"{ACC_N:,}"
    for p in spec["profiles"]:
        pc = PROFILE_CODE[p]
        acc = acceptability(spec, "S0", p)
        for a in alts:
            out[f"ddiAcc{pc}{alt_code(a)}"] = pct(acc.get(a, 0.0))
        pooled = m.first_rank_by_group(acc, groups)
        for g in groups:
            out[f"ddiAcc{pc}{GROUP_CODE[g]}"] = pct(pooled[g])

    # Scenarios: gift-buyer DDI per scenario and alternative, the leader, and the exclusions.
    for s in spec["scenarios"]:
        sc = scenario_code(s)
        ranking, excluded = m.evaluate(spec, s, GIFT)
        values = dict(ranking)
        for a in alts:
            out[f"ddiGift{sc}{alt_code(a)}"] = "excluded" if a in excluded else fmt2(values[a])
        lead = leaders(ranking)
        out[f"ddiGift{sc}Leader"] = ", ".join(alt_tex(a) for a in lead) if lead else "none"
        out[f"ddiExcluded{sc}"] = (", ".join(f"{alt_tex(a)} ({k})" for a, k in excluded.items())
                                   if excluded else "none")

    for name in out:
        if not MACRO_NAME.fullmatch(name):
            raise ValueError(f"invalid macro name {name!r} (letters only)")
    return out


HEADER = r"""% graphs/ddi-numbers.tex: GENERATED by scripts/graphs/ddi_analysis.py via scripts/ddi/ddi_numbers.py.
% Never edit by hand. Regenerate with: py scripts/graphs/ddi_analysis.py
% Every value comes from ILLUSTRATIVE inputs (data/scenarios/ddi_illustrative.json), not market data.
%
% Naming scheme: \ddi + codes. Macro names contain letters only; digits are spelled out.
%   Profiles:     Gift, Symbolic, Sustain, Invest, Retail, Jeweller (rows of tab:ddi-profiles, in order)
%   Alternatives: AOne = a1, ATwo = a2, AThree = a3, AFour = a4, AFive = a5
%   Scenarios:    SZero = S0, SOne = S1, ... ; criteria: COne = C1, ... ; groups: Natural, Lab
%
%   \ddi<Profile><Alt>          DDI in baseline S0 (2 decimals, or "excluded")
%   \ddi<Profile>Leader         leading alternative(s) in S0 (ties listed); \ddi<Profile>LeaderValue its DDI
%   \ddiGiftGapLeader/Rival     the gift-buyer pair compared in the tornado (leader vs best rival of the
%                               other category); \ddiGiftGap their DDI gap in S0 (3 decimals)
%   \ddiGiftBreakEvenCOne       break-even C1 weight for that pair (2 decimals, or "none")
%   \ddiTornadoCOneDown/Up      change in the gap when w1 is lowered/raised (signed, 3 decimals);
%                               ...Abs the magnitude; ...LowWeight/HighWeight the w1 values actually used
%   \ddiTornadoTop/Second       criteria with the largest/second-largest absolute swing in the tornado;
%                               ...Swing that swing (4 decimals, so near-ties stay visible)
%   \ddiAccSamples              number of Dirichlet weight samples
%   \ddiAcc<Profile><Alt>       first-rank acceptability in S0 (percent)
%   \ddiAcc<Profile><Group>     pooled first-rank acceptability per category (percent)
%   \ddiGift<Scenario><Alt>     gift-buyer DDI per scenario (2 decimals, or "excluded")
%   \ddiGift<Scenario>Leader    gift-buyer leader(s) per scenario
%   \ddiExcluded<Scenario>      alternatives excluded by a gate in that scenario, with the criterion, or "none"
"""


def render(numbers):
    return HEADER + "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in numbers.items())


def write_macros(spec, path):
    path.write_text(render(compute_numbers(spec)), encoding="utf-8", newline="\n")


def parse_macros(text):
    """Inverse of render(): {name: value} from a ddi-numbers.tex file (one \\newcommand per line)."""
    return {mt.group(1): mt.group(2)
            for mt in re.finditer(r"^\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}$", text, re.M)}
