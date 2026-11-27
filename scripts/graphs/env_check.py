"""Graph toolchain check: verifies that the plotting stack imports and can render a PDF figure.

Run:  py scripts/graphs/env_check.py
Prints library versions and renders a throw-away test figure to output/qa/graph-env-check.pdf.
The plotted values are a synthetic sine curve, used only to exercise rendering. This is NOT
report content and NOT data. Nothing is written to graphs/.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")                      # headless backend, no window
import matplotlib.pyplot as plt            # noqa: E402
import numpy as np                         # noqa: E402
import pandas as pd                        # noqa: E402

OUTPUTS = []                               # declares that this script produces no report graphs (qa-img)
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "output" / "qa" / "graph-env-check.pdf"


def main():
    print(f"matplotlib {matplotlib.__version__}")
    print(f"numpy      {np.__version__}")
    print(f"pandas     {pd.__version__}")
    x = np.linspace(0, 2 * np.pi, 50)
    frame = pd.DataFrame({"x": x, "y": np.sin(x)})
    fig, ax = plt.subplots(figsize=(4, 2.5))
    ax.plot(frame["x"], frame["y"], color="#B08D57")
    ax.set_title("Toolchain check (synthetic sine)")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT)
    plt.close(fig)
    print(f"rendered   {OUT.relative_to(ROOT).as_posix()} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
