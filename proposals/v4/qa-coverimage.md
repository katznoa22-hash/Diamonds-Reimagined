# Proposal: let qa-img and qa-infra check `\coverimage` inputs (V4, RT4V-02)

Status: **proposal only.** `scripts/qa/**` and `tests/**` are protected; apply after approval (A28).

## Problem
Class v0.6.0 adds `\coverimage{<file>}` (used in `main.tex` with `cover-diamond`). `qa-img` and the
qa-infra "tracked build inputs" check scan `\includegraphics` and `\ivoryfigure`, but not `\coverimage`.
A missing or untracked cover file would therefore not be reported (it would only fail the LaTeX build).

## Proposed change (`scripts/qa/qa.py`)
In the functions that collect graphics references for `qa-img` and for the qa-infra tracked-input check,
also collect the argument of `\coverimage{...}` from `main.tex` and the chapters, resolving it in
`figures/` and `graphs/` like `\ivoryfigure`. Skip arguments that start with `#` or `\` (macro parameters
and internal macros in the class).

## Regression test (`tests/test_qa.py`)
A fixture `main.tex` containing `\coverimage{missing-file}` must produce a qa-img FAIL, and
`\coverimage{cover-diamond}` with the file tracked must pass.

## Interim state
The class passes the file through a `#1` parameter (`\diamonds@coveremblem`), matching the existing
`\ivoryfigure` pattern, so `qa-img` no longer misreads the internal macro as a filename. The cover file
and its generator are tracked, and `qa-img` checks generator-to-graph reproducibility for every file in
`graphs/`, which includes `cover-diamond.pdf`.
