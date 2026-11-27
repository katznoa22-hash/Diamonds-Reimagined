---
name: qa-code
description: Check the project's Python and PowerShell code (graph generators, QA and build scripts, tests) for syntax errors and basic quality. Use after writing or changing any script, especially graph generators, or as part of qa-super.
---

# qa-code: code quality check

Lecturer's skill name: **qa-code**.

1. Run `py -B scripts/qa/qa.py code`.
2. **FAIL** means a Python syntax error. **WARN** means a missing module docstring, a line over 120 characters, or a PowerShell script without `$ErrorActionPreference = 'Stop'`.
3. Graph generators in `scripts/graphs/` must read data only from `data/` (with recorded provenance) and write only to `graphs/`. The guard also screens them before each run.
4. Then run the regression tests: `py -m unittest discover -s tests`.
