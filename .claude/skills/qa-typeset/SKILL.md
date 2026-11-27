---
name: qa-typeset
description: Check the last Diamonds Reimagined build log for typesetting quality, covering the LuaLaTeX engine, page count against the 25-page minimum, undefined references and citations, unsettled reruns, missing glyphs, overfull boxes, and leftover placeholders. Use after every build, or as part of qa-super.
---

# qa-typeset: typesetting check

Lecturer's skill name: **qa-typeset**.

1. Build: `.\scripts\build.ps1`.
2. Run `py -B scripts/qa/qa.py typeset` (add `--final` for the submission gate).
3. **FAIL:**
   - the log was not produced by LuaLaTeX
   - undefined references or citations
   - "Please (re)run"
   - missing glyphs
   - with `--final` only: fewer than 25 pages, or any `\todo`
4. **WARN:**
   - overfull boxes
   - an empty bibliography
   - before `--final`: the page count and `\todo` placeholders
5. Fix layout defects in `diamonds.cls` and build defects in `scripts/build.ps1`, then regenerate and re-run (`docs/reproducibility.md`).
