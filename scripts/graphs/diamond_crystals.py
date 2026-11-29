"""Two-panel photo figure: a natural diamond crystal and as-grown laboratory (HPHT) crystals.

Run:  py scripts/graphs/diamond_crystals.py
Composes two public-domain photographs stored in figures/ (provenance in figures/SOURCE.md).
The photographs are reproduced unaltered except for downsizing; the script only adds panel
labels. They illustrate the two products; they are not evidence for any measured claim.
"""
from pathlib import Path

from ivory_style import PALETTE, apply_style

apply_style()
import matplotlib.image as mpimg   # noqa: E402
import matplotlib.pyplot as plt    # noqa: E402

OUTPUTS = ["diamond-crystals.pdf"]
ROOT = Path(__file__).resolve().parents[2]
PANELS = [("natural-rough-diamond.jpg", "(a) Natural diamond crystal on its host rock"),
          ("hpht-crystals.jpg", "(b) As-grown HPHT laboratory crystals")]


def main():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.35), gridspec_kw={"width_ratios": [1.5, 1.8]})
    for ax, (name, title) in zip(axes, PANELS):
        ax.imshow(mpimg.imread(ROOT / "figures" / name))
        ax.set_title(title, fontsize=8.0, color=PALETTE["champagnetext"], pad=4)
        ax.axis("off")
    fig.subplots_adjust(wspace=0.05)
    out = ROOT / "graphs" / OUTPUTS[0]
    fig.savefig(out, bbox_inches="tight", dpi=220)
    plt.close(fig)
    print(f"wrote {out.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
