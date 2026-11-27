---
name: qa-super
description: Run the complete Diamonds Reimagined QA suite (bidi, table, code, img, typeset, infra, cls-version) on the current build and report FAIL/WARN findings with their responsible component. Use before every commit of report changes, at every version gate (V1-V4), or when asked for a full quality check.
---

# qa-super: full QA gate

Lecturer's skill name: **qa-super**. It orchestrates the seven specialised QA skills.

1. Rebuild first so the log is current: `.\scripts\build.ps1`.
2. Run `py -B scripts/qa/qa.py super` (add `--final` at the V4 submission gate).
3. The run writes `output/qa/qa-report.md` and `output/qa/qa-report.json`. Read them.
4. Summarize the result: FAIL count, WARN count, and every FAIL with its location.
5. For each FAIL, name the **responsible component** (see `docs/reproducibility.md`) and hand the list to the `fixer` agent. **Never patch the output by hand.**
6. After the fixes: rebuild, re-run `qa-super`, and have `detector` confirm.
7. For a version gate, save the real report as `docs/agent-runs/YYYYMMDD-qa-super.md`.

Exit code 1 means at least one FAIL. The gate is not passed.
