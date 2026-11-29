"""Shared Ivory Elegance style for all graph generators (palette identical to diamonds.cls).

Import it in every generator:  from ivory_style import PALETTE, apply_style, illustrative_tag
"""
import matplotlib

OUTPUTS = []   # style module only; it produces no graph itself (qa-img)

PALETTE = {
    "ivory": "#FBF8F0",      # page background
    "ink": "#2B2A28",        # charcoal text
    "champagne": "#B08D57",  # decorative accent: fills, rules (not text)
    "champagnetext": "#7D6235",  # accent text, 5.39:1 on ivory (class v0.5, VQ2)
    "taupe": "#6B635B",      # secondary text, 5.56:1 on ivory (class v0.5, VQ2)
    "pearl": "#EDE7DA",      # fills, rules
}


def apply_style():
    """Set matplotlib defaults so figures match the report typography and palette."""
    matplotlib.use("Agg")
    matplotlib.rcParams.update({
        "figure.facecolor": PALETTE["ivory"],
        "axes.facecolor": PALETTE["ivory"],
        "savefig.facecolor": PALETTE["ivory"],
        "axes.edgecolor": PALETTE["taupe"],
        "axes.labelcolor": PALETTE["ink"],
        "text.color": PALETTE["ink"],
        "xtick.color": PALETTE["taupe"],
        "ytick.color": PALETTE["taupe"],
        # A family *list* lets matplotlib fall back per glyph (matplotlib >= 3.6). Palatino Linotype
        # (Pagella's design) for text, DejaVu Serif for symbols it lacks (U+2192, U+2605, ...).
        # Recurring defect fixed here once for all generators (V1: arrow, V2: star).
        "font.family": ["Palatino Linotype", "DejaVu Serif", "DejaVu Sans"],
        # matplotlib doesn't see MiKTeX's TeX Gyre fonts. Palatino Linotype is the same design as
        # Pagella, but it lacks symbols such as U+2192, so symbols use mathtext (STIX has full coverage).
        "font.serif": ["TeX Gyre Pagella", "Palatino Linotype", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 9,
        "pdf.fonttype": 42,          # embed TrueType so text stays selectable in the PDF
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def place_below(fig, text, ha="right", pad_in=0.06, **style):
    """Put `text` BELOW everything already drawn in `fig`, so it cannot overlap any content.

    It measures the tight bounding box of all existing content (axes with tick and axis labels,
    colorbars, legends, figure texts), then places the text with its top edge pad_in inches under
    the lowest point. It is aligned to the right edge, the centre or the left edge of that box
    (ha = "right" / "center" / "left"). Save with bbox_inches="tight", because the text may lie
    below y = 0 in figure coordinates.
    """
    fig.canvas.draw()
    bbox = fig.get_tightbbox(fig.canvas.get_renderer())      # in inches
    w, h = fig.get_figwidth(), fig.get_figheight()
    x = {"right": bbox.x1, "center": (bbox.x0 + bbox.x1) / 2, "left": bbox.x0}[ha] / w
    return fig.text(x, (bbox.y0 - pad_in) / h, text, ha=ha, va="top", **style)


def illustrative_tag(fig, text, pad_in=0.06, fontsize=6.8):
    """Status tag (e.g. "Illustrative inputs - not market data") right-aligned below all content.

    Call it LAST, after every axes, legend, colorbar and footnote is in place (RT-12, M5).
    """
    return place_below(fig, text, ha="right", pad_in=pad_in, fontsize=fontsize,
                       color=PALETTE["taupe"], style="italic")
