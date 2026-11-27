---
name: build-report
description: Build the Diamonds Reimagined LaTeX report (LuaLaTeX + Biber) and summarize errors and warnings. Use when asked to compile, build, or check the report PDF.
---

# Build the report

1. From the repository root, run `.\scripts\build.ps1`. Use `-Clean` for a fresh build (needs approval), or `-SmokeTest` for the class and IEEE regression fixture.
2. Exit codes:
   - `0`: built and settled
   - `1`: compile error (the script prints the last 25 lines of compiler output)
   - `2`: built, but undefined references or a rerun request remain
3. If it fails, read `output/main.log`. Lines starting with `!` or `file:line:` are the errors. For citation problems, check `output/main.blg`.
4. Confirm the first log line is `This is LuaHBTeX`; LuaLaTeX is the official engine.
5. Summarize: success or failure, page count (the minimum for the final report is 25), warning count, undefined references or citations, and any remaining `\todo{}`.
6. For a full quality report, run the `qa-super` skill. Fix defects in the responsible component (`docs/reproducibility.md`), never in the output.
7. Don't use `latexmk`, because Perl isn't installed.
