"""Cover emblem: a round brilliant-cut diamond in profile, drawn as line art.

Run:  py scripts/graphs/cover_diamond.py
An original, purely geometric drawing (no data, no photograph) in the Ivory Elegance palette,
used by diamonds.cls (\\coverimage) on the title page. The facet layout is a simplified
schematic of a brilliant cut, not a measured proportion set.
"""
from pathlib import Path

from ivory_style import PALETTE, apply_style

apply_style()
import matplotlib.pyplot as plt          # noqa: E402
from matplotlib.patches import Polygon   # noqa: E402

OUTPUTS = ["cover-diamond.pdf"]
ROOT = Path(__file__).resolve().parents[2]


def main():
    fig, ax = plt.subplots(figsize=(3.0, 2.3))
    ax.set_xlim(-1.08, 1.08)
    ax.set_ylim(-1.32, 0.42)
    ax.set_aspect("equal")
    ax.axis("off")
    line = dict(color=PALETTE["champagne"], lw=0.9, solid_capstyle="round")
    t, g, crown, cul = 0.55, 1.0, 0.36, -1.25          # table half-width, girdle half-width, heights
    girdle = 0.0
    # Outline: table, crown, girdle, pavilion
    outline = [(-t, crown), (t, crown), (g, girdle), (0, cul), (-g, girdle)]
    ax.add_patch(Polygon(outline, closed=True, facecolor=PALETTE["pearl"], edgecolor="none", alpha=0.55))
    ax.add_patch(Polygon(outline, closed=True, fill=False, **{"edgecolor": line["color"], "lw": 1.2}))
    ax.plot([-g, g], [girdle, girdle], **line)
    # Crown facets (star and bezel)
    xs = [-t, -t / 3, t / 3, t]
    for x in xs:
        ax.plot([x, x * g / t * 0.8], [crown, girdle], **line)
    for a, b in zip(xs[:-1], xs[1:]):
        ax.plot([a, (a + b) / 2 * 1.6], [crown, girdle], **line)
        ax.plot([b, (a + b) / 2 * 1.6], [crown, girdle], **line)
    # Pavilion facets converging on the culet
    for x in (-g, -0.62, -0.25, 0.25, 0.62, g):
        ax.plot([x, 0], [girdle, cul], **line)
    for x in (-0.82, -0.42, 0.0, 0.42, 0.82):
        ax.plot([x, x * 0.45], [girdle, -0.55], color=PALETTE["champagne"], lw=0.5, alpha=0.8)
    out = ROOT / "graphs" / OUTPUTS[0]
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02, transparent=True)
    plt.close(fig)
    print(f"wrote {out.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
