---
name: qa-infra
description: Check the Diamonds Reimagined project infrastructure against the official requirements, covering required docs, numbered prompts, QA skills, agents, the LuaLaTeX build, the IEEE style, and that every build input is tracked by Git for clean-clone reproducibility. Use at version gates, after infrastructure changes, or as part of qa-super.
---

# qa-infra: infrastructure and reproducibility check

Lecturer's skill name: **qa-infra**.

1. Run `py -B scripts/qa/qa.py infra`.
2. **FAIL** when any of these is wrong:
   - `README.md`, `PRD.md`, `PLAN.md`, `TODO.md`, `CLAUDE.md`, `main.tex`, `diamonds.cls`, `references.bib`, `build.ps1`, or `docs/reproducibility.md` is missing
   - prompt numbering has gaps
   - a required `qa-*` skill is missing, or its frontmatter is invalid
   - one of the four agents is missing
   - the build script doesn't use LuaLaTeX exclusively
   - the biblatex style isn't `ieee`
   - an `\include`, `\addbibresource`, or graphics input is not tracked by Git
3. Fix the infrastructure itself, then re-run. For a full reproducibility proof, also build from a fresh clone (see `docs/reproducibility.md`).
