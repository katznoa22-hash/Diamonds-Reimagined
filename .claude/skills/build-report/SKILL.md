---
name: build-report
description: Build the Diamonds Reimagined LaTeX report (XeLaTeX + Biber) and summarize errors and warnings. Use when asked to compile, build, or check the report PDF.
---

# Build the report

1. From the repository root, run `.\scripts\build.ps1` (or `.\scripts\build.ps1 -Clean` for a fresh build).
2. If it fails, read the end of `output/main.log`. Lines that start with `!` or `file:line:` are the errors. For citation problems, check `output/main.blg`.
3. Summarize the result:
   - success or failure, and the page count (from `Output written on ... (N pages)`)
   - the number of LaTeX warnings, plus any undefined references or citations
   - any remaining `\todo{}` placeholders (`Grep` for `\\todo\{` in `chapters/`)
4. Don't use `latexmk`, because Perl isn't installed.
