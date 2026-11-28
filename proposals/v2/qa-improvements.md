# Proposed QA-system improvements (V2 Red Team RT-18/RT-19)

**Status: proposal, not implemented.** `scripts/qa/**`, `.claude/skills/**` and `tests/**` are protected, and the session runs in `dontAsk`, so each item needs approval and implementation by a human or an approved session.

**Why:** in V2, every defect below passed all 8 QA skills (`qa-super`: 0 FAIL): overlapping figure labels, wrong numbers in the text versus the model, an unlabelled illustrative tie described as a "finding", missing-glyph warnings from matplotlib, a model with no tests, a formula that rewarded non-disclosure, and documentation citing files that didn't exist. Under the reproducibility rule, recurring defect classes must be caught by reusable checks.

| # | Proposal | Catches | Where |
|---|---|---|---|
| Q1 | **`qa-graphs`** (new skill and `qa.py` subcommand): rerun every generator into a temporary folder with Python warnings as errors (catches missing glyphs), save deterministically (`metadata={'CreationDate': None}`), and compare hashes with `graphs/` (stale graphs) | stale figures, glyph fallback | `scripts/qa/qa.py`, `.claude/skills/qa-graphs/` |
| Q2 | Overlap assertion in the shared style: `ivory_style.assert_no_overlap(fig)` compares text extents after drawing; called in every `save()` | label and watermark collisions (Detector M5) | `scripts/graphs/ivory_style.py` (not protected; can be implemented directly) |
| Q3 | Number-macro gate: FAIL if `chapters/06-ddi.tex` contains literal decimals inside the Illustrative Evaluation section | text and model drifting apart (RT-19) | `qa.py typeset` or a new `qa-numbers` |
| Q4 | `qa-infra`: FAIL if a `data/**` folder lacks a README or SOURCE (rule 3); FAIL if a repository path quoted in `docs/*.md` or `prompts/*.md` doesn't exist; FAIL if `scripts/ddi/*.py` has no `tests/test_*.py` | RT-01 (missing records), untested model | `scripts/qa/qa.py` |
| Q5 | `qa-img` caption rule: a figure whose generator reads a JSON file with `status` containing ILLUSTRATIVE must have "illustrative" in its caption | unlabelled illustrative data | `scripts/qa/qa.py` |
| Q6 | `qa-typeset --final`: FAIL on any `\needsource` (from the class log count) and on "Empty bibliography"; WARN on ivorybox titles that name an older version than the current one | stale status boxes (RT-05), EV1 | `scripts/qa/qa.py` |
| Q7 | Property tests for every DDI criterion (range, monotonicity in each input, dominance), with ṽ below, equal to and above v° | INC-20261128-01 class of defects | `tests/test_ddi.py` (partly in `proposals/v2/tests/test_ddi.py`) |
| Q8 | Red Team IDs prefixed per run (for example `RT-V2-07`) | ID collisions between runs (Investigator) | agent prompt convention (`.claude/agents/red-team.md`) |
