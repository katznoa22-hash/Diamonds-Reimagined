"""Conceptual life-cycle system boundaries for mined and laboratory-grown gem diamonds.

Run:  py scripts/graphs/lca_boundaries.py
A code-generated illustration with NO footprint data. It shows which life-cycle stages a
study may or may not include, which is why published footprint figures are not directly
comparable (chapters/04-environment-ethics.tex).
"""
from pathlib import Path

from ivory_style import PALETTE, apply_style, illustrative_tag

apply_style()
import matplotlib.pyplot as plt                          # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402

OUTPUTS = ["lca-boundaries.pdf"]
ROOT = Path(__file__).resolve().parents[2]

MINED = ["Exploration", "Mining &\nprocessing ore", "Rough sorting\n& trading", "Cutting &\npolishing",
         "Grading &\nretail", "Use, resale,\nend of life"]
GROWN = ["Equipment &\nseed production", "Growth\n(HPHT / CVD)", "Post-growth\ntreatment", "Cutting &\npolishing",
         "Grading &\nretail", "Use, resale,\nend of life"]
# Neutral wording: a figure cannot carry a [source pending] marker, so it states no empirical claim.
ELECTRICITY = "Electricity mix of the growth location: a modelling assumption each study must state"


def chain(ax, y, stages, label):
    ax.text(-0.45, y, label, ha="right", va="center", fontsize=7.6, weight="bold")
    for i, s in enumerate(stages):
        x = i * 1.55
        ax.add_patch(FancyBboxPatch((x, y - 0.32), 1.36, 0.64, boxstyle="round,pad=0.02,rounding_size=0.05",
                                    facecolor=PALETTE["ivory"], edgecolor=PALETTE["taupe"], lw=0.8))
        ax.text(x + 0.68, y, s, ha="center", va="center", fontsize=6.0, linespacing=1.1)
        if i:
            ax.annotate("", xy=(x - 0.02, y), xytext=(x - 0.23, y),
                        arrowprops=dict(arrowstyle="-|>", color=PALETTE["taupe"], lw=0.7))


def boundary(ax, x0, x1, y0, y1, text, color, ls):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, edgecolor=color, lw=1.1, ls=ls))
    ax.text(x0 + 0.05, y1 + 0.06, text, fontsize=6.6, color=color, va="bottom")


def main():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.set_xlim(-2.3, 9.3)
    ax.set_ylim(-0.75, 2.75)
    ax.axis("off")
    chain(ax, 1.75, MINED, "Mined")
    chain(ax, 0.45, GROWN, "Laboratory-\ngrown")
    # Boundaries start left of the first box but right of the row labels (labels end at x = -0.45).
    # Two example boundaries a study might choose (illustrative, not taken from any specific study)
    boundary(ax, -0.08, 4.6, 0.03, 2.2, "Boundary A: 'cradle to gate' (rough production only)",
             PALETTE["champagne"], "-")
    boundary(ax, -0.14, 7.62, -0.05, 2.5, "Boundary B: 'cradle to retail'", PALETTE["ink"], "--")
    ax.text(2.2, -0.55, ELECTRICITY, ha="center", fontsize=6.6, color=PALETTE["taupe"], style="italic")
    ax.annotate("", xy=(2.2, 0.12), xytext=(2.2, -0.42),
                arrowprops=dict(arrowstyle="-|>", color=PALETTE["taupe"], lw=0.7))
    illustrative_tag(fig, "Conceptual illustration – no footprint data")
    out = ROOT / "graphs" / OUTPUTS[0]
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {out.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
