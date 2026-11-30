"""Conceptual structure diagram of the Diamond Decision Index (DDI).

Run:  py scripts/graphs/ddi_structure.py
This is a code-generated illustration of the framework's structure only. It contains
no data, scores or weights.
"""
from pathlib import Path

from ivory_style import PALETTE, apply_style

apply_style()
import matplotlib.pyplot as plt                          # noqa: E402
from matplotlib.patches import FancyBboxPatch            # noqa: E402

OUTPUTS = ["ddi-structure.pdf"]
ROOT = Path(__file__).resolve().parents[2]

# Alternatives a1-a5 of Chapter 5 (chapters/05-alternatives.tex, sec:alt-set).
# One layout for all five: identifier / category / qualifier, wrapped by word so that no line is
# wider than its 2.2-unit box (V4 maintenance F1: one-line labels overflowed into neighbours).
ALTERNATIVES = [r"$a_1$" + "\nNatural\nstandard\ndocumentation",
                r"$a_2$" + "\nNatural\nenhanced\ntraceability",
                r"$a_3$" + "\nLaboratory-grown\nHPHT",
                r"$a_4$" + "\nLaboratory-grown\nCVD",
                r"$a_5$" + "\nLaboratory-grown\nverified\ntraceability"]
# Short lines so every label fits inside its 1.78-unit criterion box.
CRITERIA = ["Purchase\ncost", "Physical\nquality", "Certification\n& traceability",
            "Environmental\nevidence", "Audience\nacceptance", "Economic\nuncertainty\n& resale"]

# Layout (data units; 1 unit is about 38 pt). Full-width boxes span the whole criteria row,
# so every vertical arrow from a criterion or an alternative lands on them.
CRIT_W, CRIT_STEP, CRIT_X0 = 1.78, 1.94, 1.15
CRIT_XS = [CRIT_X0 + i * CRIT_STEP for i in range(6)]
FULL_W = (CRIT_XS[-1] - CRIT_XS[0]) + CRIT_W          # 11.48: left edge of C1 to right edge of C6
ALT_GAP = 0.12
N_ALT = len(ALTERNATIVES)
ALT_W = (FULL_W - (N_ALT - 1) * ALT_GAP) / N_ALT
ALT_XS = [6 - FULL_W / 2 + ALT_W / 2 + i * (ALT_W + ALT_GAP) for i in range(N_ALT)]


def box(ax, x, y, w, h, text, fill, edge, size=8.5, weight="normal", color=None):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                facecolor=fill, edgecolor=edge, linewidth=0.9))
    ax.text(x, y, text, ha="center", va="center", fontsize=size, weight=weight,
            color=color or PALETTE["ink"], linespacing=1.15)


def arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=PALETTE["taupe"], lw=0.8, shrinkA=0, shrinkB=0),
                zorder=1)


def main():
    fig, ax = plt.subplots(figsize=(6.3, 4.3))
    ax.set_xlim(0, 12)
    ax.set_ylim(0.3, 8.45)
    ax.axis("off")

    # Layer 1: the five alternatives of Chapter 5, each feeding the gate box (up to four-line labels)
    alt_y, alt_h = 7.6, 1.5
    for x, a in zip(ALT_XS, ALTERNATIVES):
        box(ax, x, alt_y, ALT_W, alt_h, a, PALETTE["pearl"], PALETTE["taupe"], size=7.4)
    # Layer 2: gates (wording matches chapters/06-ddi.tex, sec:ddi-gates)
    gate_y, gate_h = 6.25, 0.6
    box(ax, 6, gate_y, FULL_W, gate_h, "Gates (non-negotiable thresholds), e.g. recognized grading report present",
        "white", PALETTE["champagne"], size=8)
    for x in ALT_XS:
        arrow(ax, x, alt_y - alt_h / 2, x, gate_y + gate_h / 2)
    # Layer 3: criteria C1-C6
    crit_y, crit_h = 4.75, 1.3
    for k, (x, c) in enumerate(zip(CRIT_XS, CRITERIA), start=1):
        box(ax, x, crit_y, CRIT_W, crit_h, f"$C_{k}$\n{c}", PALETTE["ivory"], PALETTE["champagne"], size=7)
        arrow(ax, x, gate_y - gate_h / 2, x, crit_y + crit_h / 2)
    # Layer 4: weights (the label sits on an ivory patch so the arrows pass behind it)
    w_y, w_h = 2.95, 0.6
    ax.text(6, 3.72, r"indicators  $\rightarrow$  normalized scores (0–1)", ha="center", va="center",
            fontsize=7.6, color=PALETTE["taupe"], style="italic", zorder=4,
            bbox=dict(boxstyle="square,pad=0.15", facecolor=PALETTE["ivory"], edgecolor="none"))
    box(ax, 6, w_y, FULL_W, w_h,
        "Stakeholder weight profile (elicited or illustrative input, never an established fact)",
        PALETTE["pearl"], PALETTE["taupe"], size=8)
    for x in CRIT_XS:
        arrow(ax, x, crit_y - crit_h / 2, x, w_y + w_h / 2)
    # Layer 5: aggregation and robustness
    agg_y, agg_h = 1.85, 0.6
    box(ax, 6, agg_y, FULL_W, agg_h,
        r"Aggregation (weighted sum baseline)  $\rightarrow$  DDI score per alternative",
        "white", PALETTE["champagne"], size=8, weight="bold")
    arrow(ax, 6, w_y - w_h / 2, 6, agg_y + agg_h / 2)
    sens_y, sens_h = 0.75, 0.55
    box(ax, 6, sens_y, FULL_W, sens_h, "Sensitivity and rank-stability analysis", PALETTE["ivory"],
        PALETTE["taupe"], size=7.8, color=PALETTE["taupe"])
    arrow(ax, 6, agg_y - agg_h / 2, 6, sens_y + sens_h / 2)

    out = ROOT / "graphs" / OUTPUTS[0]
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {out.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
