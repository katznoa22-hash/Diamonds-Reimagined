# diamonds.cls changelog

The `qa-cls-version` skill checks that the newest entry here matches `\ProvidesClass` and `\DiamondsClassVersion` in `diamonds.cls`, and the version line in `output/main.log`.

## v0.3 (2026/11/27)
- **Fonts (F4):** TeX Gyre Pagella, Heros, and Cursor are detected with fontspec's `\IfFontExistsTF` (searches font paths) instead of `\IfFileExists` (TeX input paths only, so the fallback was always taken). The Georgia/Calibri/Consolas fallback remains but now emits a class warning.
- **Math (F7):** `unicode-math` with TeX Gyre Pagella Math when the font is found; otherwise Computer Modern with a class warning.
- **Bibliography (F1):** `\printbibliography` prints only when at least one entry was cited (in this run or, via the `.aux`, the previous run). With zero citations it is omitted with a class warning, so an empty bibliography no longer leaves a false "undefined references" / "Please (re)run Biber" state.
- **`ivorytable` (F6):** alternating rows use `pearl!45` and the page colour (`tablebase`: `ivory` in `screen`, white in `print`) instead of always white.
- **Regression fix:** `\nocite` is now wrapped (`\NewCommandCopy` + `\protected\def`) instead of patched with etoolbox's `\pretocmd`, which broke biblatex's `\nocite` (`File ended while scanning definition of \etb@resrvda` at `\begin{document}`).

## v0.2 (2026/11/27)
- The engine check accepts any Unicode TeX engine (`\RequireTUTeX`). LuaLaTeX is official; XeLaTeX produces a class warning.
- Bibliography style changed from `authoryear` to **IEEE** (`style=ieee,sorting=none`, Biber).
- **Banner:** a champagne band on the title page showing course and team.
- **`ivorytable`** environment: caption above, booktabs rules, alternating pearl rows.
- **`\ivoryfigure`** helper for figures from `figures/` and `graphs/`.
- `\DiamondsClassVersion` and `\DiamondsClassDate` macros, and a version line written to the log.
- `xcolor` is loaded with the `table` option.

## v0.1 (2026/11/26)
- First class: Ivory Elegance palette, TeX Gyre fonts, chapter/section styles, fancyhdr header and footer, title page, `\todo`.
- *Correction (2026-11-27):* the TeX Gyre fonts were **intended but never loaded**. The `\IfFileExists` test always fell back to Georgia/Calibri without warning, until v0.3 (INC-20261127-01).
