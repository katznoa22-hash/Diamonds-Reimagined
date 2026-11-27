---
name: qa-img
description: Check that every figure and graph used in the Diamonds Reimagined report exists, is of adequate resolution, and that every graph in graphs/ is original and reproducible from a generator script in scripts/graphs/. Use after adding figures or graphs, or as part of qa-super.
---

# qa-img: figure and graph check

Lecturer's skill name: **qa-img**.

1. Run `py -B scripts/qa/qa.py img`.
2. **FAIL** means one of two things. Either an `\includegraphics` or `\ivoryfigure` target is missing, or a file in `graphs/` has no generator script in `scripts/graphs/` that names it, which breaks the "original Python-generated graphs" requirement.
3. **WARN** means a PNG narrower than 1200 px. Prefer PDF (vector) output from matplotlib.
4. Fix a graph by changing its generator script and regenerating it (`py scripts/graphs/<name>.py`). Never edit a file in `graphs/` by hand.
