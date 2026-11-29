"""Conceptual comparison of the two gem-diamond growth routes, HPHT and CVD.

Run:  py scripts/graphs/growth_methods.py
A code-generated schematic with NO measured data. Every label restates a process feature
described in the sources cited in chapters/02-technology.tex (eatonmagana2016cvd,
eatonmagana2017hpht, eatonmagana2024update, may2000thinfilms). It is not to scale.
"""
from pathlib import Path

from ivory_style import PALETTE, apply_style, illustrative_tag

apply_style()
import matplotlib.pyplot as plt                                          # noqa: E402
from matplotlib.patches import Ellipse, FancyBboxPatch, Polygon, Rectangle  # noqa: E402

OUTPUTS = ["growth-methods.pdf"]
ROOT = Path(__file__).resolve().parents[2]
P = PALETTE
FS = 6.9


def arrow(ax, xy, xytext, color=None, lw=0.8):
    ax.annotate("", xy=xy, xytext=xytext,
                arrowprops=dict(arrowstyle="-|>", color=color or P["taupe"], lw=lw))


def label(ax, x, y, text, ha="left", color=None, **kw):
    ax.text(x, y, text, ha=ha, va="center", fontsize=FS, color=color or P["ink"], linespacing=1.15, **kw)


def hpht(ax):
    ax.set_title("HPHT: diamond-stable conditions in a press", fontsize=8.0, color=P["champagnetext"])
    arrow(ax, (1.5, 3.0), (1.5, 3.5), color=P["ink"], lw=1.4)
    arrow(ax, (1.5, 0.6), (1.5, 0.1), color=P["ink"], lw=1.4)
    label(ax, 1.5, 3.72, "high pressure applied by the press", ha="center", color=P["taupe"])
    ax.add_patch(FancyBboxPatch((0.4, 0.65), 2.2, 2.3, boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor=P["pearl"], edgecolor=P["taupe"], lw=0.9))
    ax.add_patch(Rectangle((0.55, 2.35), 1.9, 0.45, facecolor=P["ink"], alpha=0.75, lw=0))
    ax.text(1.5, 2.575, "carbon source", ha="center", va="center", fontsize=FS, color=P["ivory"])
    ax.add_patch(Rectangle((0.55, 1.05), 1.9, 1.2, facecolor=P["champagne"], alpha=0.35, lw=0))
    ax.text(1.5, 1.75, "molten metal flux\n(Fe, Ni, Co)", ha="center", va="center", fontsize=FS)
    ax.add_patch(Polygon([(1.3, 0.8), (1.7, 0.8), (1.5, 1.03)], closed=True,
                         facecolor=P["ivory"], edgecolor=P["ink"], lw=0.7))
    label(ax, 0.42, 0.42, "seed: the crystal\ngrows here", ha="right", color=P["taupe"])
    arrow(ax, (1.27, 0.86), (0.47, 0.5), lw=0.6)
    arrow(ax, (2.85, 1.0), (2.85, 2.6), color=P["champagnetext"])
    label(ax, 2.95, 1.8, "temperature\ngradient:\ncarbon migrates\nto the seed", color=P["champagnetext"])
    label(ax, 1.6, -0.5, "Cuboctahedral crystals; metallic inclusions possible;\n"
          "getters reduce nitrogen, boron gives blue type IIb", ha="center", color=P["taupe"])


def cvd(ax):
    ax.set_title("CVD: growth from a gas below 1 atm", fontsize=8.0, color=P["champagnetext"])
    ax.add_patch(FancyBboxPatch((0.3, 0.55), 2.6, 2.75, boxstyle="round,pad=0.02,rounding_size=0.1",
                                facecolor=P["ivory"], edgecolor=P["taupe"], lw=0.9))
    label(ax, 2.8, 3.1, "vacuum chamber", ha="right", color=P["taupe"])
    arrow(ax, (0.75, 2.95), (0.75, 3.55), color=P["ink"])
    label(ax, 0.75, 3.72, "CH$_4$ in excess H$_2$", ha="center", color=P["ink"])
    arrow(ax, (2.45, 0.1), (2.45, 0.6), color=P["taupe"])
    label(ax, 2.55, 0.25, "pump", color=P["taupe"])
    arrow(ax, (0.68, 2.15), (-0.2, 2.15), color=P["champagnetext"], lw=1.1)
    label(ax, -0.2, 2.42, "microwaves", color=P["champagnetext"])
    ax.add_patch(Ellipse((1.62, 1.95), 1.5, 0.95, facecolor=P["champagne"], alpha=0.35, edgecolor="none"))
    ax.text(1.62, 1.97, "plasma; atomic H\netches graphite\nrather than diamond", ha="center", va="center", fontsize=FS)
    ax.add_patch(Rectangle((0.75, 0.9), 1.7, 0.12, facecolor=P["taupe"], lw=0))
    for x in (0.95, 1.45, 1.95):
        for k in range(3):
            ax.add_patch(Rectangle((x, 1.02 + k * 0.07), 0.32, 0.065,
                                   facecolor=P["pearl"] if k % 2 else P["ivory"], edgecolor=P["ink"], lw=0.5))
    label(ax, 3.0, 1.15, "seed plates:\nlayer-by-layer\ngrowth", color=P["ink"])
    label(ax, 1.6, -0.5, "Near-colourless gem CVD: typically type IIa;\n"
          "often HPHT-treated after growth to remove brown", ha="center", color=P["taupe"])


def main():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 3.0))
    for ax, xlim in ((a, (-0.9, 4.1)), (b, (-0.6, 4.2))):
        ax.set_xlim(*xlim)
        ax.set_ylim(-0.85, 3.95)
        ax.set_aspect("equal")
        ax.axis("off")
    hpht(a)
    cvd(b)
    fig.subplots_adjust(wspace=0.12)
    illustrative_tag(fig, "Conceptual schematic, not to scale; no measured data")
    out = ROOT / "graphs" / OUTPUTS[0]
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {out.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
