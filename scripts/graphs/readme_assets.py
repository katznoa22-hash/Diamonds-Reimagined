"""README images: page previews of the final PDF, figure previews, and the multi-agent workflow diagram.

Run:  py scripts/graphs/readme_assets.py
All files are generated (never edited by hand) and written to graphs/ as readme-*.png, for README.md only;
they are not used in the report.
- Figure previews: the report's own generators are re-run with Figure.savefig redirected to PNG, so a
  preview is drawn by exactly the code that draws the report figure (the report PDFs are not rewritten).
- Page previews: rasterized from the committed submission PDF with an in-process PDF renderer
  (PyMuPDF or pypdfium2). If neither is installed they are skipped and the script says so.
- The workflow diagram illustrates the documented process (docs/multi-agent-workflow.md); it is not a
  record of a run. Records of real runs are in docs/agent-runs/.
"""
import io
from pathlib import Path

from ivory_style import PALETTE, apply_style

apply_style()
import matplotlib.figure                              # noqa: E402
import matplotlib.pyplot as plt                       # noqa: E402
from matplotlib.patches import FancyBboxPatch         # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "submission" / "Diamonds-Reimagined-noavital.pdf"
# Physical page numbers (1-based) of the submission PDF shown in the README.
PAGES = {"readme-page-cover.png": 1, "readme-page-ddi.png": 23,
         "readme-page-photos.png": 17, "readme-page-analysis.png": 28}
# (report graph stem, generator module, function to call)
FIG_JOBS = [("diamond-crystals", "diamond_crystals", "main"), ("growth-methods", "growth_methods", "main"),
            ("four-cs", "four_cs", "main"), ("kp-production-2024", "kp_production", "main"),
            ("ddi-structure", "ddi_structure", "main"), ("ddi-scenarios", "ddi_analysis", "scenarios"),
            ("ddi-tornado", "ddi_analysis", "tornado")]
FIGS = [stem for stem, _, _ in FIG_JOBS]
# Literal list: qa-img reads OUTPUTS as text (scripts/qa/qa.py, GRAPH_OUTPUTS), not by running the code.
# The four readme-page-*.png files are produced only once a PDF renderer is installed (A29).
OUTPUTS = ["readme-workflow.png", "readme-page-cover.png", "readme-page-ddi.png", "readme-page-photos.png",
           "readme-page-analysis.png", "readme-fig-diamond-crystals.png", "readme-fig-growth-methods.png",
           "readme-fig-four-cs.png", "readme-fig-kp-production-2024.png", "readme-fig-ddi-structure.png",
           "readme-fig-ddi-scenarios.png", "readme-fig-ddi-tornado.png"]
assert set(OUTPUTS) == {"readme-workflow.png", *PAGES, *(f"readme-fig-{n}.png" for n in FIGS)}


def renderer():
    """Return a function (pdf_path, page_index, dpi) -> PNG bytes, or None if no renderer is installed."""
    try:
        import pymupdf  # PyMuPDF (pinned in requirements.txt; A29)

        def render(path, index, dpi):
            with pymupdf.open(path) as doc:
                return doc[index].get_pixmap(dpi=dpi).tobytes("png")
        return render
    except ImportError:
        pass
    try:
        import pypdfium2 as pdfium

        def render(path, index, dpi):
            doc = pdfium.PdfDocument(str(path))
            img = doc[index].render(scale=dpi / 72).to_pil()
            buf = io.BytesIO()
            img.save(buf, format="PNG")
            doc.close()
            return buf.getvalue()
        return render
    except ImportError:
        return None


def box(ax, x, y, w, h, title, body, fill, edge):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                facecolor=fill, edgecolor=edge, lw=1.1))
    ax.text(x + w / 2, y + h - 0.13, title, ha="center", va="top", fontsize=10.5, weight="bold",
            color=PALETTE["ink"])
    ax.text(x + w / 2, y + h - 0.42, body, ha="center", va="top", fontsize=8.2, color=PALETTE["taupe"],
            linespacing=1.35)


def arrow(ax, x0, y0, x1, y1, label=None):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=PALETTE["champagnetext"], lw=1.1))
    if label:
        ax.text((x0 + x1) / 2 + 0.1, (y0 + y1) / 2, label, ha="left", va="center", fontsize=7.6,
                color=PALETTE["champagnetext"], style="italic")


def workflow():
    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.6)
    ax.axis("off")
    pearl, champ, ivory = PALETTE["pearl"], PALETTE["champagne"], PALETTE["ivory"]
    box(ax, 2.6, 4.45, 4.8, 1.0, "Noa & Avital (project owners)",
        "topic, requirements, approvals, decisions\nprompts/01-21, docs/decisions.md", pearl, champ)
    box(ax, 2.6, 3.0, 4.8, 1.05, "Main session (orchestrator)",
        "delegates and relays findings between agents\ncommits only via safe-commit / safe-push", ivory, champ)
    arrow(ax, 5.0, 4.45, 5.0, 4.07, "prompt / approval")
    agents = [("Detector", "read-only: build, QA,\ntests, check_repo"),
              ("Fixer", "minimal fix in the\nresponsible component"),
              ("Red Team", "adversarial review:\nsources, logic, security"),
              ("Incident Investigator", "root cause, blameless\nreport in incidents/")]
    xs = [0.2, 2.65, 5.1, 7.55]
    for (name, body), x in zip(agents, xs):
        box(ax, x, 1.25, 2.25, 1.25, name, body, ivory, champ)
        arrow(ax, 5.0, 3.0, x + 1.125, 2.52)
    arrow(ax, 2.45, 1.75, 2.65, 1.75)
    arrow(ax, 4.9, 1.75, 5.1, 1.75)
    ax.text(5.0, 0.95, "Skills: qa-super  (qa-bidi, qa-table, qa-code, qa-img, qa-typeset, qa-infra, "
            "qa-cls-version)  ·  build-report  ·  log-incident", ha="center", fontsize=8.4,
            color=PALETTE["ink"])
    ax.text(5.0, 0.62, "A guard hook (scripts/hooks/guard.py) enforces each role's permissions.",
            ha="center", fontsize=8.4, color=PALETTE["ink"])
    ax.text(5.0, 0.18, "Illustration of the documented workflow (docs/multi-agent-workflow.md). "
            "Records of actual runs: docs/agent-runs/, incidents/.", ha="center", fontsize=7.6,
            color=PALETTE["taupe"], style="italic")
    out = ROOT / "graphs" / "readme-workflow.png"
    fig.savefig(out, dpi=170, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    print(f"wrote {out.relative_to(ROOT).as_posix()}")


def figure_previews():
    """Re-run the report generators; every savefig of the wanted stem is written as a PNG preview only."""
    import importlib
    original = matplotlib.figure.Figure.savefig
    wanted = {}

    def redirected(self, fname, *args, **kwargs):
        stem = Path(str(fname)).stem
        if stem in wanted:
            kwargs.update(dpi=200, transparent=False)
            out = ROOT / "graphs" / f"readme-fig-{stem}.png"
            original(self, out, *args, **kwargs)
            print(f"wrote {out.relative_to(ROOT).as_posix()}")

    matplotlib.figure.Figure.savefig = redirected
    try:
        for stem, module, func in FIG_JOBS:
            wanted.clear()
            wanted[stem] = True
            mod = importlib.import_module(module)
            if func == "main":
                mod.main()
            else:
                getattr(mod, func)(mod.m.load_scenarios())
            plt.close("all")
    finally:
        matplotlib.figure.Figure.savefig = original


def page_previews(render):
    for name, page in PAGES.items():
        (ROOT / "graphs" / name).write_bytes(render(PDF, page - 1, 110))
        print(f"wrote graphs/{name} (PDF page {page})")


def main():
    workflow()
    figure_previews()
    render = renderer()
    if render is None:
        print("No in-process PDF renderer (PyMuPDF or pypdfium2) is installed: page previews were NOT "
              "generated (approval-queue item A29).")
        return
    page_previews(render)


if __name__ == "__main__":
    main()
