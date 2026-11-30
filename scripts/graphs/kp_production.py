"""Natural rough diamond production by country, 2024 (Kimberley Process data).

Run:  py scripts/graphs/kp_production.py
Data: data/kimberley-process/kp-2024-production.csv (provenance in SOURCE.md; BibTeX key
eco-kp2024summary). Verified source data, transcribed from the KP Annual Global Summary 2024;
the script plots the printed values unchanged and only computes shares of the printed total.
WP4 (V2): the only verified economic series available at V2; no price data is plotted because
none has been verified (docs/research/verified/economics.md).
"""
import csv
from pathlib import Path

from ivory_style import PALETTE, apply_style, place_below

apply_style()
import matplotlib.pyplot as plt  # noqa: E402

OUTPUTS = ["kp-production-2024.pdf"]
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "kimberley-process" / "kp-2024-production.csv"
TOTAL_CT = 107_903_013.87     # printed "Totals" row (SOURCE.md); checked against the column sum below
TOP_N = 7


def main():
    with DATA.open(encoding="utf-8", newline="") as fh:
        rows = [(r["country"], float(r["production_volume_ct"])) for r in csv.DictReader(fh)]
    if abs(sum(v for _, v in rows) - TOTAL_CT) > 0.01:
        raise SystemExit("kp_production: CSV volumes do not sum to the printed KP total")
    rows.sort(key=lambda r: r[1], reverse=True)
    top, rest = rows[:TOP_N], rows[TOP_N:]
    labels = [c.replace("Congo, Democratic Republic of", "DR Congo") for c, _ in top] + [f"Other ({len(rest)})"]
    values = [v / 1e6 for _, v in top] + [sum(v for _, v in rest) / 1e6]
    shares = [100 * v * 1e6 / TOTAL_CT for v in values]

    # Drawn at its printed width (0.8\linewidth = 4.09 in, chapters/03-economics.tex) so the fonts
    # print at their nominal size, >= 7 pt (V4 maintenance F2; at 5.4 in they printed at ~5.4 pt).
    fig, ax = plt.subplots(figsize=(4.1, 1.9))      # height near the old printed 2.05 in (page budget)
    y = range(len(labels))[::-1]
    ax.barh(list(y), values, color=PALETTE["champagne"], edgecolor=PALETTE["champagnetext"], lw=0.6, height=0.62)
    for yi, v, s in zip(y, values, shares):
        ax.text(v + 0.5, yi, f"{v:.1f} Mct ({s:.0f}%)", va="center", fontsize=7.2, color=PALETTE["ink"])
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels, fontsize=7.6, color=PALETTE["ink"])
    ax.set_xlabel("Natural rough production, million carats (2024)", fontsize=8)
    ax.set_xlim(0, max(values) * 1.4)          # room for the longest value label at the narrower width
    ax.tick_params(axis="x", labelsize=7.2)
    fig.tight_layout()
    place_below(fig, "Source: Kimberley Process, Annual Global Summary 2024.\nShares of the printed total "
                f"({TOTAL_CT / 1e6:.1f} Mct).", fontsize=7.0, color=PALETTE["taupe"])
    fig.savefig(ROOT / "graphs" / OUTPUTS[0], bbox_inches="tight")


if __name__ == "__main__":
    main()
