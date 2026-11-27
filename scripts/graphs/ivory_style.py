"""Shared Ivory Elegance style for all graph generators (palette identical to diamonds.cls).

Import it in every generator:  from ivory_style import PALETTE, apply_style
"""
import matplotlib

OUTPUTS = []   # style module only; it produces no graph itself (qa-img)

PALETTE = {
    "ivory": "#FBF8F0",      # page background
    "ink": "#2B2A28",        # charcoal text
    "champagne": "#B08D57",  # accent
    "taupe": "#8A8178",      # secondary text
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
        "font.family": "serif",
        # matplotlib doesn't see MiKTeX's TeX Gyre fonts. Palatino Linotype is the same design as
        # Pagella, but it lacks symbols such as U+2192, so symbols use mathtext (STIX has full coverage).
        "font.serif": ["TeX Gyre Pagella", "Palatino Linotype", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 9,
        "pdf.fonttype": 42,          # embed TrueType so text stays selectable in the PDF
        "axes.spines.top": False,
        "axes.spines.right": False,
    })
