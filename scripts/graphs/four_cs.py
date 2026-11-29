"""Compact original illustration of the 4Cs of diamond quality.

Run:  py scripts/graphs/four_cs.py
Original vector icons in the Ivory Elegance palette. The only factual wording is taken from the
verified source cited in the caption (gia2026fourcs: colour measures the absence of colour; carat
weight is measured in metric carats). The icons are schematic, not grading standards or data.
"""
from pathlib import Path

from ivory_style import PALETTE, apply_style

apply_style()
import matplotlib.pyplot as plt                                     # noqa: E402
from matplotlib.colors import LinearSegmentedColormap               # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch, Polygon      # noqa: E402

OUTPUTS = ["four-cs.pdf"]
ROOT = Path(__file__).resolve().parents[2]
P = PALETTE


def gem(ax, cx, cy, s, fill=None):
    """Brilliant-cut profile centred at (cx, cy) with half-width s."""
    pts = [(cx - 0.55 * s, cy + 0.36 * s), (cx + 0.55 * s, cy + 0.36 * s), (cx + s, cy),
           (cx, cy - 1.15 * s), (cx - s, cy)]
    ax.add_patch(Polygon(pts, closed=True, facecolor=fill or P["pearl"], edgecolor=P["champagne"], lw=1.0))
    ax.plot([cx - s, cx + s], [cy, cy], color=P["champagne"], lw=0.7)
    for x in (-0.55, 0.0, 0.55):
        ax.plot([cx + x * s, cx], [cy, cy - 1.15 * s], color=P["champagne"], lw=0.5)


def main():
    fig, axes = plt.subplots(1, 4, figsize=(6.6, 1.55))
    titles = ["Colour", "Clarity", "Cut", "Carat weight"]
    notes = ["absence of colour", "", "", "in metric carats"]   # only verified wording (gia2026fourcs)
    for ax, t, n in zip(axes, titles, notes):
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-1.55, 1.15)
        ax.set_aspect("equal")
        ax.axis("off")
        ax.text(0, 0.98, t, ha="center", fontsize=8.2, color=P["champagnetext"], weight="bold")
        ax.text(0, -1.5, n, ha="center", fontsize=7.0, color=P["ink"])
    # Colour: two stones, colourless to tinted, along a neutral-to-warm bar (no grade letters)
    cmap = LinearSegmentedColormap.from_list("tint", [P["ivory"], "#E9D9A6"])
    axes[0].imshow([[0, 1]], cmap=cmap, extent=(-1.0, 1.0, -1.05, -0.9), aspect="auto")
    gem(axes[0], -0.5, 0.25, 0.42, fill=P["ivory"])
    gem(axes[0], 0.5, 0.25, 0.42, fill="#E9D9A6")
    # Clarity: one stone with two small marks
    gem(axes[1], 0, 0.25, 0.7)
    for (x, y) in [(-0.18, 0.05), (0.2, -0.25)]:
        axes[1].add_patch(Circle((x, y), 0.045, color=P["taupe"]))
    # Cut: faceted profile
    gem(axes[2], 0, 0.25, 0.7)
    # Carat weight: stone on a balance pan
    axes[3].add_patch(FancyBboxPatch((-0.75, -0.75), 1.5, 0.1, boxstyle="round,pad=0.02",
                                     facecolor=P["taupe"], lw=0))
    axes[3].plot([0, 0], [-0.65, -1.05], color=P["taupe"], lw=1.2)
    axes[3].plot([-0.35, 0.35], [-1.05, -1.05], color=P["taupe"], lw=1.2)
    gem(axes[3], 0, 0.15, 0.55)
    fig.subplots_adjust(wspace=0.05)
    out = ROOT / "graphs" / OUTPUTS[0]
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {out.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
