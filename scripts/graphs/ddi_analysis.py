"""DDI analysis graphs from ILLUSTRATIVE inputs (data/scenarios/ddi_illustrative.json).

Run:  py scripts/graphs/ddi_analysis.py
Produces: a stakeholder decision matrix, a scenario analysis, a sensitivity tornado and a
rank-robustness chart. Every figure is labelled "illustrative inputs"; none shows market data.
Also writes graphs/ddi-numbers.tex: LaTeX macros for every number chapters/06-ddi.tex quotes
(computed by scripts/ddi/ddi_numbers.py, the same code the regression test checks).
"""
import math
import sys
from pathlib import Path

from ivory_style import PALETTE, apply_style, illustrative_tag, place_below

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "ddi"))
import ddi_model as m                                    # noqa: E402
import ddi_numbers as dn                                 # noqa: E402

apply_style()
import matplotlib.pyplot as plt                          # noqa: E402
from matplotlib.colors import LinearSegmentedColormap    # noqa: E402
from matplotlib.patches import Patch                     # noqa: E402

OUTPUTS = ["ddi-decision-matrix.pdf", "ddi-scenarios.pdf", "ddi-tornado.pdf", "ddi-robustness.pdf",
           "ddi-numbers.tex"]
OUT = ROOT / "graphs"
TAG = "Illustrative inputs – not market data"
ALT_SHORT = {"a1": "a1 Natural", "a2": "a2 Natural+trace", "a3": "a3 Lab HPHT", "a4": "a4 Lab CVD",
             "a5": "a5 Lab+trace"}
ALT_COLOR = {"a1": PALETTE["ink"], "a2": PALETTE["champagne"], "a3": PALETTE["taupe"], "a4": "#C9BBA0",
             "a5": PALETTE["pearl"]}
# a5's pearl fill is close to the ivory background, so it gets a champagne outline.
ALT_EDGE = {"a5": PALETTE["champagne"]}
ALT_TEXT = {"a1": "white"}                               # label colour on the bar (default: ink)
GROUP_SHORT = {"Natural": "Nat", "Laboratory-grown": "Lab"}
CMAP = LinearSegmentedColormap.from_list("ivory", [PALETTE["ivory"], PALETTE["pearl"], PALETTE["champagne"],
                                                   "#6E5530"])
CMAP.set_bad(PALETTE["pearl"])                           # gate-excluded cells (NaN) are not coloured as 0
# Printed size (V4 maintenance F2): the matrix, tornado and robustness figures are included at
# \linewidth (13 cm = 5.12 in, chapters/06-ddi.tex). They are drawn at that width with a constrained
# layout, so the saved PDF is printed at about 1:1 and every font (>= 7 pt) prints at >= 7 pt.
PRINT_W = 5.1


def bar_style(a):
    # facecolor, not color: color= would override edgecolor and drop a5's outline.
    edge = ALT_EDGE.get(a)
    return {"facecolor": ALT_COLOR[a], "edgecolor": edge or ALT_COLOR[a], "linewidth": 0.6 if edge else 0}


def legend_handles(alts):
    return [Patch(label=ALT_SHORT[a], **bar_style(a)) for a in alts]


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote graphs/{name}")


def gate_text(spec, k, tau):
    """'C3 ≥ L2' for ordinal criteria, otherwise 'C5 ≥ 0.50'."""
    levels = spec["anchors"].get(k, {}).get("levels_max")
    return f"{k} ≥ L{round(tau * levels)}" if levels else f"{k} ≥ {tau:.2f}"


def decision_matrix(spec):
    profiles = list(spec["profiles"])
    alts = list(spec["alternatives"])
    scores = m.score_alternatives(spec, "S0")
    _, excluded = m.gate(scores, spec["gates"])
    grid = [[math.nan if a in excluded else m.ddi(scores[a], spec["profiles"][p]) for a in alts] for p in profiles]
    fig, ax = plt.subplots(figsize=(PRINT_W, 1.7), layout="constrained")   # V4 page budget: ~old height
    im = ax.imshow(grid, cmap=CMAP, vmin=0, vmax=1, aspect="auto")
    for i, row in enumerate(grid):
        feasible = [v for j, v in enumerate(row) if alts[j] not in excluded]
        top = max(feasible) if feasible else None
        # Stars over FEASIBLE alternatives only; ties: mark every leader (V2 fixes RT-11).
        best = {j for j, v in enumerate(row) if alts[j] not in excluded and v >= top - 1e-12}
        for j, v in enumerate(row):
            label = "gate" if alts[j] in excluded else f"{v:.2f}"
            ax.text(j, i, label + (" ★" if j in best else ""), ha="center", va="center", fontsize=7.5,
                    color="white" if (alts[j] not in excluded and v > 0.62) else PALETTE["ink"],
                    weight="bold" if j in best else "normal")
    # Two-line column labels ("a2" / "Natural+trace") so five columns fit at the printed width.
    ax.set_xticks(range(len(alts)), [ALT_SHORT[a].replace(" ", "\n", 1) for a in alts], fontsize=7)
    ax.set_yticks(range(len(profiles)), profiles, fontsize=7.5)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.set_label("DDI (0–1)", fontsize=7)
    cb.ax.tick_params(labelsize=7.0)
    illustrative_tag(fig, TAG)
    save(fig, OUTPUTS[0])


def scenarios(spec):
    names = list(spec["scenarios"])
    alts = list(spec["alternatives"])
    profiles = ["Value-focused gift buyer", "Symbolic engagement buyer", "Investment-motivated buyer"]
    # Drawn at the printed width (\linewidth) so its 7 pt text prints at 7 pt (V4 maintenance, prompt 21).
    fig, axes = plt.subplots(1, 3, figsize=(PRINT_W, 1.6), sharey=True, layout="constrained")
    width = 0.84 / len(alts)
    exclusions = {}                                       # scenario -> {alt: criterion}; gates ignore profiles
    for ax, p in zip(axes, profiles):
        for j, a in enumerate(alts):
            xs, vals, xs_excl = [], [], []
            for i, s in enumerate(names):
                ranking, excluded = m.evaluate(spec, s, p)
                exclusions.setdefault(s, {}).update(excluded)
                x = i + (j - (len(alts) - 1) / 2) * width
                if a in excluded:
                    xs_excl.append(x)
                else:
                    xs.append(x)
                    vals.append(dict(ranking)[a])
            if xs:
                ax.bar(xs, vals, width, **bar_style(a))
            for x in xs_excl:                             # excluded by a gate: marked, never plotted as 0
                ax.bar(x, 0.10, width, fill=False, edgecolor=PALETTE["taupe"], linewidth=0.5, ls=":")
                ax.text(x, 0.05, "×", ha="center", va="center", fontsize=7, color=PALETTE["ink"])
        ax.set_title(p, fontsize=7.5)
        ax.set_xticks(range(len(names)), [s.replace("S", "") if i else s for i, s in enumerate(names)],
                      fontsize=7.0)      # "S0 1 2 ... 6": seven labels fit a 1.5 in panel at 7 pt
        ax.set_ylim(0, 1)
        ax.tick_params(labelsize=7.0)
    axes[0].set_ylabel("DDI", fontsize=7.5)
    fig.legend(handles=legend_handles(alts), loc="outside upper center", ncol=len(alts), fontsize=7.0,
               frameon=False, handlelength=1.0, columnspacing=0.8)
    # Footnote generated from the data: name each exclusion that actually occurs, or say nothing.
    notes = []
    for s in names:
        thresholds = spec["scenarios"][s].get("gates", spec["gates"])
        for a, k in exclusions.get(s, {}).items():
            notes.append(f"{s}: {ALT_SHORT[a]} fails the {gate_text(spec, k, thresholds[k])} gate")
    if notes:
        place_below(fig, "× = excluded by a gate (not scored, not zero). " + "; ".join(notes) + ".",
                    ha="center", fontsize=7.0, color=PALETTE["taupe"])
    illustrative_tag(fig, TAG)
    save(fig, OUTPUTS[1])


def tornado(spec):
    p = dn.GIFT
    t = dn.tornado_data(spec, p, "S0")
    fig, ax = plt.subplots(figsize=(PRINT_W, 1.6), layout="constrained")
    if t is None:                                         # all feasible alternatives tie: nothing to compare
        ax.axis("off")
        ax.text(0.5, 0.5, f"{p}: all feasible alternatives tie in S0, so there is no gap to analyse.",
                ha="center", va="center", fontsize=7.5, transform=ax.transAxes)
        illustrative_tag(fig, TAG)
        save(fig, OUTPUTS[2])
        return
    a, b, base, eff, w, delta = t["a"], t["b"], t["base"], t["effects"], t["weights"], t["delta"]
    order = sorted(m.CRITERIA, key=lambda k: max(abs(eff[k][0]), abs(eff[k][1])))
    labels, clipped = [], False
    for k in order:
        lo_w, hi_w = t["ranges"][k]
        label = f"{k} {m.CRITERION_NAMES[k]}"
        if abs((w[k] - lo_w) - delta) > 1e-9 or abs((hi_w - w[k]) - delta) > 1e-9:
            clipped = True                                # honest label: show the range actually used
            label += f" (w {lo_w:.2f}–{hi_w:.2f})"
        labels.append(label)
    for i, k in enumerate(order):
        lo, hi = eff[k]
        ax.barh(i, lo, color=PALETTE["taupe"], height=0.55)
        ax.barh(i, hi, color=PALETTE["champagne"], height=0.55)
    ax.axvline(0, color=PALETTE["ink"], lw=0.7)
    ax.axvline(-base, color=PALETTE["ink"], lw=0.7, ls=":")
    # Label inside the plot, on the zero-gap side of the dotted line, below the bottom bar, so it
    # never crowds the criterion labels (V4 maintenance F2).
    ax.text(-base, -0.75, " ranking flips here" if base > 0 else "ranking flips here ", fontsize=7.0,
            color=PALETTE["ink"], va="center", ha="left" if base > 0 else "right")
    ax.set_ylim(-1.1, len(order) - 0.4)
    ax.set_yticks(range(len(order)), labels, fontsize=7)
    ax.set_xlabel(f"Change in DDI({ALT_SHORT[a]}) − DDI({ALT_SHORT[b]}); base gap {base:+.3f}", fontsize=7)
    pts = round(delta * 100)
    if clipped:
        title = f"{p}:\nweight of each criterion lowered (grey) / raised (gold) by up to {pts} points"
    else:
        title = f"{p}:\nweight of each criterion −{pts} (grey) / +{pts} (gold) points"
    ax.set_title(title, fontsize=7.5)
    ax.tick_params(labelsize=7.0)
    illustrative_tag(fig, TAG)
    save(fig, OUTPUTS[2])


def robustness(spec):
    profiles = list(spec["profiles"])
    alts = list(spec["alternatives"])
    groups = spec["groups"]
    fig, ax = plt.subplots(figsize=(PRINT_W, 1.5), layout="constrained")
    for i, p in enumerate(profiles):
        acc = dn.acceptability(spec, "S0", p)
        pooled = m.first_rank_by_group(acc, groups)
        left = 0.0
        for a in alts:
            share = acc.get(a, 0.0)
            ax.barh(i, share, left=left, height=0.6, **bar_style(a))
            if share >= 0.07:            # narrower segments: share shown in the pooled column only
                ax.text(left + share / 2, i, f"{share:.0%}", ha="center", va="center",
                        fontsize=7.0, color=ALT_TEXT.get(a, PALETTE["ink"]))
            left += share
        ax.text(1.02, i, "  ".join(f"{GROUP_SHORT.get(g, g)} {pooled[g]:.0%}" for g in groups),
                ha="left", va="center", fontsize=7.0, color=PALETTE["ink"], clip_on=False)
    # Heading sits above the top bar (bottom-anchored), so it cannot touch the first row's label.
    ax.text(1.02, len(profiles) - 0.45, "Pooled first rank", ha="left", va="bottom", fontsize=7.0,
            color=PALETTE["taupe"], style="italic", clip_on=False)
    ax.set_yticks(range(len(profiles)), profiles, fontsize=7)
    ax.set_xlim(0, 1)
    ax.set_xlabel(f"Share of {dn.ACC_N:,} weight samples (Dirichlet around the profile) in which the alternative "
                  "ranks first", fontsize=7.2)
    # Legend outside the axes (constrained layout reserves its space), so it cannot collide with the
    # "Pooled first rank" heading (V4 maintenance, prompt 21).
    fig.legend(handles=legend_handles(alts), loc="outside upper center", ncol=len(alts), fontsize=7.0,
               frameon=False, handlelength=1.0, columnspacing=0.8)
    ax.tick_params(labelsize=7.0)
    illustrative_tag(fig, TAG)
    save(fig, OUTPUTS[3])


def numbers(spec):
    dn.write_macros(spec, OUT / OUTPUTS[4])
    print(f"wrote graphs/{OUTPUTS[4]}")


def main():
    spec = m.load_scenarios()
    # Defensive invariants: refuse to draw graphs from malformed inputs.
    for s in spec["scenarios"]:
        for a, v in m.score_alternatives(spec, s).items():
            assert all(0.0 <= x <= 1.0 for x in v.values()), (s, a, v)
    missing = set(spec["alternatives"]) - set(ALT_SHORT)
    assert not missing, f"no label/colour for {missing}"
    decision_matrix(spec)
    scenarios(spec)
    tornado(spec)
    robustness(spec)
    numbers(spec)


if __name__ == "__main__":
    main()
