# diamonds.cls changelog

The `qa-cls-version` skill checks that the newest entry here matches `\ProvidesClass` and `\DiamondsClassVersion` in `diamonds.cls`, and the version line in `output/main.log`.

## v0.5.0 (2026/11/29)
- **Accessible colours (VQ2):** new `champagnetext` (#7D6235) for all coloured text (chapter label, section numbers, page numbers, caption labels, box titles, links, title-page banner). `taupe` darkened from #8A8178 to #6B635B. WCAG contrast: 5.39:1 and 5.56:1 on ivory, 4.64:1 and 4.79:1 on pearl (computed with the WCAG 2.x formula). The light `champagne` (#B08D57, 2.91:1) remains for rules and borders only.
- **Text block (VQ6):** text width 13 cm, horizontally centred, for about 75–80 characters per line at 11 pt; top and bottom margins reduced to 2.5 cm and 2.7 cm.
- **Heading hierarchy:** tighter, explicit spacing for chapter, section, and subsection headings.
- **`final` option:** a release build stops with an error if any `\todo` or pending `\needsource` remains (for V4).
- Design work package WP5 (allocation changed to Noa, prompt 13).

## v0.4.1 (2026/11/28)
- **Float placement (Detector M4):** figures were stranded on half-empty float pages. The class now sets `\topfraction` 0.85, `\bottomfraction` 0.6, `\textfraction` 0.12, `\floatpagefraction` 0.75, `topnumber` 3, `bottomnumber` 2 and `totalnumber` 5, so more and larger floats fit on text pages and a float page must be at least three-quarters full. Chapters are unchanged. (v0.5 is reserved for the design work.)

## v0.4 (2026/11/27)
- **Evidence status:** `\needsource{…}` prints a discreet "[source pending]" marker. The count is reported as a class warning at the end of the run, and V4 must have none.
- **`ivorybox`** callout environment (champagne frame, pearl fill) for definitions, assumptions, and key points.
- Header comment updated: the build now uses LuaLaTeX.
- `cleveref` (`capitalize,noabbrev`) for consistent cross-references such as "Chapter 2" and "Table 3".
- `amsmath` is loaded before `unicode-math` (editorial review defect).
- Each `\needsource` also writes its description and page to the log, so the evidence register can be reconciled with the PDF (editorial review defect).
- **`\needsource` is line-breakable (M6):** a break is allowed before the marker (`\allowbreak`) and between "[source" and "pending]" (small stretchable glue), so the marker can no longer force an overfull line. Counting and logging are unchanged.
- **`\filepath{…}` (M6):** monospaced repository path (url package `\DeclareUrlCommand`, not a link) that can break after `/`, `.`, `-` and `_`. Chapters use it instead of `\texttt{…}` for paths.
- **`L{<width>}` column type (M8):** ragged-right paragraph column (`>{\raggedright\arraybackslash}p{…}`) for text-heavy table cells. `array` and `url` are now required explicitly (both were already loaded indirectly).
- **Line breaking:** `\emergencystretch` set to 1.5em. A stretchable `\Urlmuskip` was tried and **reverted**: it produced visible gaps inside paths ("docs / research / …") and did not remove the overfull line.
- **Known defect (open, WP5):** one overfull line (14.0 pt) remains, at `chapters/01-introduction.tex` lines 65–68, where a `\filepath` sits in an itemize paragraph.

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
