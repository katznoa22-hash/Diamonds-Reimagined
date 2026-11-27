# Reproducibility Rule (mandatory)

> **A defect is fixed where it comes from.** Every defect in the PDF, a graph, a table, or the build is fixed in the component responsible for it: a **Skill**, the **CLS**, a **generator script**, or the **build script**. The output is then **regenerated** and **regression-tested**. Isolated hand patches that hide a defect are not allowed, for example editing the generated PDF, a generated graph, or a `.bbl` file, or adding one-off spacing hacks inside a chapter.

## Procedure
1. **Detect.** `detector` (or a QA skill) reports the defect with evidence and names the responsible component.
2. **Attribute.** Decide which of these is responsible:

   | Symptom | Responsible component |
   |---|---|
   | Layout, colours, fonts, headers, tables, or figure style | `diamonds.cls` (bump the version and add a line to `docs/cls-changelog.md`) |
   | Graph content or appearance | `scripts/graphs/<name>.py` |
   | Build, compiler, or Biber behaviour | `scripts/build.ps1` |
   | A missed defect class | the relevant QA skill (`.claude/skills/qa-*`) and its check |
   | A wrong statement in the text | the chapter source, with a citation; this is a content fix, not a style patch |

3. **Fix.** `fixer` changes only that component.
4. **Regenerate.** Run `.\scripts\build.ps1`, plus the graph scripts when graphs are affected.
5. **Regression-test.** Run `py -m unittest discover -s tests` and `qa-super`, and have `detector` re-check that the defect is gone and that nothing new appeared.
6. **Record.** For anything non-trivial, a line in `docs/agent-runs/`; for regressions or critical defects, an incident in `incidents/`.

## Reproducible build
- Every input to the PDF must be tracked by Git: `main.tex`, `chapters/`, `diamonds.cls`, `references/`, `figures/`, and the generator scripts and data for `graphs/`. The `qa-infra` skill checks this.
- One command builds everything from a clean clone: `.\scripts\build.ps1`.
- Clean-clone verification is **pending** (A12 in `docs/approval-queue.md`).
