# V1 Expert Committee: Editorial Design and LaTeX Production

- **Reviewer role:** Editorial Design and LaTeX Production expert (V1 expert committee).
- **Date:** 2026-11-27.
- **Scope:** a read-only review of `diamonds.cls` v0.4 (2026/11/27), `docs/cls-changelog.md`, and `main.tex`, measured against the **Ivory Elegance** brief. This memo is the only file written. No build was run, and no class or chapter file was changed.
- **Method:** I read the class source line by line. Every line number refers to `diamonds.cls` v0.4 unless it says otherwise. I computed the contrast ratios by hand with the WCAG 2.x relative-luminance formula, because a scripted check was not available in this session. Before any V2 colour decision rests on them, the Fixer should confirm them with a small unit test (proposed in section 3, D2).
- **Limits:** statements about rendered output (for example "small caps fall back to upright") are **predictions from the source**. Each is marked *verify* and needs confirming on a built PDF and `output/main.log`.

---

## 1. Assessment of the current class against the brief

### 1.1 Palette (lines 74–84)

| Token | Hex | Role (line) | Verdict |
|---|---|---|---|
| `ivory` | `#FBF8F0` | page background (75, 81) | On brief. Warm and low-glare. |
| `ink` | `#2B2A28` | body text (76, 82) | On brief. A warm charcoal, never pure black. |
| `champagne` | `#B08D57` | headings, numbers, rules, captions, page numbers (77) | On brief as an **accent**, but it is also used for **text** that fails contrast (see 1.12). |
| `taupe` | `#8A8178` | secondary text: subsections, header, subtitle, URLs, `\needsource` (78) | Tasteful, but it fails 4.5:1 everywhere it is used for small text. |
| `pearl` | `#EDE7DA` | boxes, zebra rows, header rule (79) | Good as a fill. As a hairline it is nearly invisible (1.16:1 on ivory). |

The palette is coherent and restrained, and it reads as "jewelry catalogue" rather than "corporate". There is **no deep accent** for small coloured text (a darker gold or a darker taupe), so champagne and taupe are being asked to do jobs they cannot do legibly at small sizes. Lines 83–84 (`tablebase`) correctly make the table base colour follow the `screen`/`print` option.

### 1.2 Fonts (lines 86–109)

- **Text:** TeX Gyre Pagella (Palatino design), loaded by file name (90–92). This is the right choice: a humanist old-style serif with calligraphic warmth that suits a luxury-publication tone. Bold, italic, and bold italic are all mapped.
- **Sans:** TeX Gyre Heros (Helvetica design) (95–97), used for the chapter label, subsections, header, footer, captions, the title-page banner and subtitle, `ivorybox` labels, and `\todo`. Pairing Palatino with Helvetica is functional but generic. See the disagreement in 5.3.
- **Mono:** TeX Gyre Cursor (100–102). Acceptable; it will rarely appear.
- **Math:** TeX Gyre Pagella Math through `unicode-math` (106–108). Correct, and it matches the text face. **`amsmath` is not loaded before `unicode-math`** (defect D7).
- **Fallbacks:** Georgia, Calibri, and Consolas, each with a class warning (93, 98, 103). This is good practice after INC-20261127-01. The warning should stay a `qa-typeset` FAIL condition (criterion A3).
- There is **no `\linespread`** and no paragraph-shape or widow/club settings, so LaTeX's defaults apply (D8).

### 1.3 Geometry and page (lines 24, 37)

- A4, 11pt, `oneside`, with a 2.6 cm side margin and 3 cm top and bottom. The text block is therefore **158 mm wide**.
- At 11pt Pagella, a 158 mm measure gives an **estimated 85–95 characters per line**. That is above the 60–75 range that is typographically comfortable for continuous reading, and it is the main reason the page may feel more "office report" than "elegant". *Verify* by measuring the built PDF (criterion A9).
- The whitespace is generous vertically (3 cm top and bottom) but not horizontally. The brief calls for "generous but purposeful whitespace", so this is the wrong way round.

### 1.4 Title page and banner (lines 149–173)

- The structure is good: a top banner, a title framed by two short champagne rules (159, 165), the author, team, course and date at the foot, and `\vfill` doing the balancing.
- **Banner (155–157):** champagne fill with `\small\sffamily\scshape` ivory text. **Ivory on champagne is 2.91:1**, which fails WCAG for small text (D1). The banner is also limited to the text width rather than running to the page edge, which makes it read as a box rather than a band. The comment at line 154 calls it a "full text-width champagne band", so the behaviour matches the comment, but the brief would be better served by a full-bleed band (V2 item P6).
- **Redundancy:** the course and team print in the banner (157) **and again** at lines 169–170 (D11).
- The title is `\fontsize{34}{40}` Pagella in ink (161), which is elegant. The subtitle is `\Large\sffamily` taupe (163), at 14.4pt regular: that does not count as "large text" under WCAG (which needs 18pt regular or 14pt bold), so 3.60:1 fails (D3).
- Line 152 (`\pagecolor{ivory}` inside the title page) is redundant with line 81, but harmless.
- There are no PDF metadata hooks: `\title` and `\author` are not passed to `hyperref` (D6).

### 1.5 Chapter style (lines 112–118)

- The display format is a champagne small-caps "Chapter N" label in sans `\large`, then the title in `\Huge` Pagella ink, then a 0.6 pt champagne rule. This is clean and on brief.
- `\titlespacing*{\chapter}{0pt}{20pt}{28pt}` (118) starts the chapter title only about 20 pt below the top margin. A luxury-publication opener normally drops the title a third of the way down the page (a "sink"). This is V2 item P1.
- The label uses the literal word "Chapter" (114) rather than `\chaptername`. That is fine for an English-only report.
- *Verify:* the small caps at 114 depend on Heros exposing an `smcp` feature to fontspec. If the log shows `Font shape 'TU/texgyreheros(0)/m/sc' undefined`, the label, the header (127) and the banner (156) silently fall back to upright (D9).
- Starred chapters (Abstract, Contents, Bibliography) get the title and rule without the label. That is consistent.

### 1.6 Section and subsection styles (lines 119–122)

- **Section (119–120):** `\Large` Pagella ink, with the number in champagne. This is good. No `\titlespacing` is set, so titlesec's default spacing applies; that is acceptable but not tuned.
- **Subsection (121–122):** `\large` **sans, in taupe**. There are three problems:
  1. 12pt regular taupe is **3.60:1**, which fails 4.5:1 (D3).
  2. A subsection heading that is lighter than the body text reads as *less* important than the text beneath it, which inverts the hierarchy.
  3. The serif-to-sans switch between levels 1 and 2 makes the hierarchy feel like two systems instead of one.
- **No `\subsubsection` or `\paragraph` style.** The `report` defaults apply: an unnumbered bold serif in default colour. This is inconsistent with the levels above it (D10).

### 1.7 Header and footer (lines 124–133)

- The header reads "Diamonds Reimagined" (left, taupe sans small caps) and `\leftmark` (right, taupe sans), over a pearl hairline. The footer is a centred champagne page number. The concept is restrained and correct.
- **Contrast:** taupe header text is 3.60:1 and the champagne page number is 2.91:1 (D2, D3). Running heads are secondary, but page numbers are navigational information.
- **Hairline (131):** pearl on ivory is **1.16:1**, which is effectively invisible on screen and likely to vanish in print. The redefinition also drops fancyhdr's trailing `\vskip-\headrulewidth`, a 0.4 pt shift that is cosmetic only (D13).
- **`\leftmark` (128):** with `\nouppercase` this gives "Chapter 1. Title". Starred chapters that only call `\addcontentsline` (for example the Abstract in `chapters/00-abstract.tex`) do not set a mark, so a multi-page abstract has an empty or stale right header. There is also no truncation for long chapter titles (D12).
- `\fancypagestyle{plain}` (132–133) correctly gives chapter-opening pages a footer only.

### 1.8 Captions (line 136)

- `small, sf`, with a champagne bold label and a period separator. The style is consistent and elegant.
- The champagne label is 2.91:1 at 10pt bold, which fails (D2).
- Placement is handled by **where `\caption` is written**: above in `ivorytable` (180) and below in `\ivoryfigure` (190). That is correct, but the caption package is not told about it (`position=top` for tables), so the above/below skip is guessed automatically. This should be explicit (D14).
- There is no rule for justification of long or short captions, and no `width` limit, so a two-line caption runs the full 158 mm measure.

### 1.9 `ivorytable` (lines 175–183)

- The interface is good: caption, label and column spec are mandatory, so every table gets a caption and a `tab:` label by construction. It uses booktabs rules, `\small`, and pearl zebra rows that follow the page colour.
- Known interaction to *verify*: `\rowcolors` combined with booktabs leaves **uncoloured gaps** (`\aboverulesep`/`\belowrulesep`) between a pearl row and `\midrule`/`\bottomrule` (D5).
- The zebra contrast is pearl!45 on ivory, about 1.07:1 (approximate, from luminance interpolation). It is barely perceptible, which is acceptable as a "whisper" but hard to see in print.
- It is missing: placement override (hard-wired `[htbp]`), width control (no `tabularx`; wide tables will overfull), numeric alignment (no `siunitx`), a source or notes line under the table, and multi-page support. See V2 items P4 and P5.

### 1.10 `\ivoryfigure` (lines 185–191)

- The interface is good: the width is optional (default `0.85\linewidth`) and the caption sits below.
- It is missing: a **height cap** (`height=…,keepaspectratio`), so a tall portrait graph can overrun the page; a **short caption** for the List of Figures; and a **source or credit line**, which matters for an academic report that must show provenance (D15, P3).

### 1.11 `ivorybox` (lines 204–211)

- A champagne frame, pearl!40 fill, and an uppercase champagne sans label. This is a nice callout, and the documented "does not break across pages" limit is honest.
- The champagne label on pearl is **2.51:1**, the worst pair in the class (D2).
- `\MakeUppercase` sans with no letter-spacing looks cramped. Uppercase labels need +5 to +10 % tracking (`microtype`'s `\textls`) to look refined.
- The 0.4 pt champagne frame on all four sides is a little "form-like". A left rule only, or a top and bottom hairline, is more editorial (P8).

### 1.12 `\needsource` marker (lines 193–202)

- `\textsuperscript{\sffamily\scriptsize\color{taupe}[source pending]}` prints 8pt raised taupe at 3.60:1, and a counter reports the total at the end of the run (201–202). The integrity mechanism is sound.
- Problems:
  1. **The argument `#1` is thrown away** (198–200). What each claim needs is not written to the log or to a list, so a reviewer cannot get a "what is still unsourced" list from the build (D4).
  2. There is no `\unskip`, so `claim \needsource{…}` leaves a space before the superscript.
  3. There is no `final` mode in which `\needsource` (and `\todo`) become errors. Today the V4 rule depends on someone reading a warning.
- On loudness, see 5.2.

### 1.13 Bibliography (lines 48–69; `main.tex` line 35)

- IEEE (`style=ieee,sorting=none`) through Biber, the official requirement, with `heading=bibintoc`. Correct.
- The citation-detection guard (55–69) is a sound engineering fix for the empty-`.bbl` false-rerun state.
- It inherits the body size and has no styling, so the references look like the default biblatex IEEE style. That is academically safe. For the brief, set the bibliography in `\small` with a champagne-free, ink-only label column, which keeps it credible.
- Citation numbers are coloured `champagne!80!black` (138–139), which is **4.33:1**, just short of 4.5:1 (D2).

### 1.14 hyperref and the print option (lines 70, 138–139)

- `colorlinks=true` is unconditional, so `[print]` still prints champagne and taupe link text (D6).
- There is no `pdftitle`, `pdfauthor`, `pdfsubject`, `pdfkeywords`, `bookmarksnumbered`, or `pdfdisplaydoctitle`, so the PDF's title bar shows the file name (D6).

---

## 2. Measurable visual-quality acceptance criteria (proposed for the PRD)

Each criterion names a **measurement** and the **component** that enforces it, so that a failure is fixed in the responsible component (CLAUDE.md rule 8).

### 2.1 Contrast (WCAG 2.x relative luminance, hand-computed; verify with test D2)

Relative luminance (approximate to 4 decimal places): ivory 0.9394, white 1.0000, ink 0.0232, taupe 0.2246, champagne 0.2897, pearl 0.8022, champagne!80!black 0.1785.

| Foreground on background | Ratio | 4.5:1 (small text) | 3:1 (large text, 18pt or 14pt bold) |
|---|---|---|---|
| ink `#2B2A28` on ivory `#FBF8F0` | **13.51:1** | Pass (AAA ≥ 7) | Pass |
| ink on white (print) | 14.34:1 | Pass | Pass |
| **taupe `#8A8178` on ivory** | **3.60:1** | **Fail** | Pass |
| taupe on white (print) | 3.82:1 | Fail | Pass |
| taupe on pearl (`\todo` box) | 3.10:1 | Fail | Pass (barely) |
| champagne `#B08D57` on ivory | 2.91:1 | Fail | **Fail** |
| champagne on white | 3.09:1 | Fail | Pass (barely) |
| champagne on pearl (ivorybox label) | 2.51:1 | Fail | Fail |
| ivory on champagne (banner) | 2.91:1 | Fail | Fail |
| champagne!80!black on ivory (links, citations) | 4.33:1 | Fail (narrowly) | Pass |
| pearl on ivory (header hairline) | 1.16:1 | n/a | Below 3:1 non-text guidance |

**Answer to the brief's question:** taupe on ivory is **3.60:1** and **does not meet 4.5:1** for small text. It is acceptable only for text of 18pt or more (or 14pt bold). In this class taupe is used at 14.4pt regular or smaller everywhere (lines 122, 127–128, 163, 169–172, 200, 219), so every current use fails.

**Proposed accessible companions** (hand-computed, verify):
- `taupedeep` **`#6E665E`**: 5.31:1 on ivory and 4.58:1 on pearl. It keeps the warm grey hue.
- `gold` (antique gold) **`#8A6A3A`**: 4.71:1 on ivory and 4.71:1 for ivory text on it (the banner). On pearl it is 4.06:1, so it is not for use on pearl fills.

**Criteria**
- **A1.** Every text colour or background pair used at under 18pt regular (or under 14pt bold) is at least **4.5:1**. Larger text, and essential non-text elements such as graph lines, are at least **3:1**. Purely decorative rules are exempt. *Enforced by:* `diamonds.cls` colour tokens, plus a proposed unit test that parses the `\definecolor` lines and checks a declared pair table.
- **A2.** Body text is `ink` (13.51:1). No pure `#000000` text appears outside graphs (*verify* against `\normalcolor`, D16).

### 2.2 Typesetting cleanliness (`qa-typeset`)

- **A3.** 0 font-fallback class warnings, and 0 `Missing character` warnings.
- **A4.** **0 overfull `\hbox` and 0 overfull `\vbox`** in the final build, regardless of size. Underfull boxes with badness 10000 are at most 5, each listed.
- **A5.** 0 undefined references or citations, 0 "rerun" messages after the settled build, and 0 `\todo` and 0 `\needsource` at V4 (enforced by a `final` class option, P10).
- **A6.** 0 widow or club lines: `\widowpenalty` and `\clubpenalty` at 10000 in the class (D8). Spot-check is a manual review of 5 random pages per version gate, logged in `docs/agent-runs/`.

### 2.3 Size and measure

- **A7.** Minimum sizes at final size: body **11pt**; captions and tables **10pt** (`\small`); footnotes **9pt**; **no text under 8pt anywhere**, including graph tick labels and the `\needsource` marker.
- **A8.** Leading: body baselineskip **13.6pt or more** (about 1.24×), achieved with `\linespread{1.05}` on Pagella's 13.6pt default.
- **A9.** **Line length: 60–80 characters per line** (average of the body paragraphs), measured with `pdftotext -layout` on 3 sample pages. This requires a narrower text block (P2).

### 2.4 Floats, captions and figures (`qa-table`, `qa-img`)

- **A10.** Caption placement is 100 % consistent: **table captions above, figure captions below**. Every table goes through `ivorytable` and every figure through `\ivoryfigure`; there are no raw `table`/`figure` environments in `chapters/`.
- **A11.** Every graph is an **original, code-generated vector PDF** in `graphs/`, produced by a script in `scripts/graphs/` from data with provenance. There are 0 raster graphs. Raster photographs, if any, are in `figures/` at **300 dpi or more** at their printed size, with a credit line.
- **A12.** Every graph script imports the **shared style module** (P9) and passes a check in `qa-code` or `qa-img` that it calls `apply_ivory_style()` and does not hard-code colours or fonts.
- **A13.** In graphs: font TeX Gyre Heros (to match the sans captions); tick labels at least 8pt and axis labels at least 9pt at final size; line width at least 1.0 pt; the palette only from class tokens; no chart junk (no 3-D, no shadows, no full grid boxes). Every series is distinguishable in **greyscale** (by marker or dash as well as hue).
- **A14.** Figures are no wider than `\linewidth` and no taller than `0.45\textheight` (enforced in `\ivoryfigure`).
- **A15.** Numeric table columns are **decimal-aligned** (`siunitx` `S` columns), units are in the header and not the cells, and there are no vertical rules.

### 2.5 Structure and page budget

- **A16.** The page count meets the requirement of **at least 25 pages**. The **target is 30–36 pages**, so that a tightened measure (P2) or a cut section cannot drop the report below the minimum. I propose this split:

| Block | Pages |
|---|---|
| Title, abstract, contents, list of figures and list of tables | 4 |
| Executive summary (P7) | 1–2 |
| Chapter 1, Introduction | 2–3 |
| Chapter 2, Technology | 4–5 |
| Chapter 3, Economics | 4–5 |
| Chapter 4, Environment and ethics | 3 |
| Chapter 5, Alternatives | 2–3 |
| Chapter 6, DDI / decision model | 4–5 |
| Chapter 7, Validation | 2 |
| Chapter 8, Risks and limitations | 2 |
| Chapter 9, Conclusions | 1–2 |
| References | 2–3 |

  *Open decision for the humans:* whether the lecturer's "25 pages" counts the front matter. Until that is confirmed, I recommend that `qa-typeset` checks **arabic-numbered pages of 25 or more** as the safe interpretation. The committee should record the choice in `docs/decisions.md`. I have not seen any statement of how the lecturer counts.
- **A17.** Figure density: at least 1 figure or table per 4 body pages, and at most 1 float per page on average.
- **A18.** The PDF metadata (title, author, subject, keywords) is populated, and the bookmarks mirror the contents (checked with `pdfinfo`).

---

## 3. V2 design plan (prioritized)

Every item is implemented in `diamonds.cls`, with a version bump and a changelog entry, or in a shared graph-style file. None belongs in chapters.

### Priority 1: legibility and integrity (do first, low risk)

- **P0 (D1–D3): accessible colour tokens.** Add `taupedeep #6E665E` and `gold #8A6A3A`.
  - Use `gold` for small coloured text: caption labels, section numbers, page numbers, the chapter label, links and citations, and the `ivorybox` label.
  - Use `taupedeep` for secondary text: the header, the subtitle, URLs and `\needsource`.
  - Keep `champagne` for rules, frames and large display elements only. Change the banner to ivory text on `gold`.
  - *Rationale:* this keeps the warm metallic identity while every small-text pair passes 4.5:1. It is a change to tokens only.
- **P10 (D4): `final` class option and a `\needsource` log.** In `final` mode, `\needsource` and `\todo` raise `\ClassError`. In every mode, each `\needsource` writes `#1` and the page to the log (`\ClassInfo` or a `\typeout` line in a fixed format that `qa-typeset` can parse) and to an optional `\listofpendingsources`.
  - *Rationale:* this turns the V4 rule from "read the warnings" into a hard gate, and gives reviewers the actual list of what still needs a source.
- **P11 (D6): hyperref metadata and a print-aware link style.** Use `pdfusetitle` or `\hypersetup{pdftitle=\@title, pdfauthor=…}` in `\AtBeginDocument`, plus `pdfsubject`, `pdfkeywords` (through a new `\keywords{}`), `bookmarksnumbered` and `pdfdisplaydoctitle`. Under `[print]`, set link colours to `ink` (or use `hidelinks`).
  - *Rationale:* a professional PDF, and the print option becomes genuinely print-ready.

### Priority 2: page architecture (the biggest visual gain)

- **P2: measure and leading.** Narrow the text block to about **140 mm** (for example `textwidth=140mm`, centred, or an inner and outer pair if `twoside` is adopted later), with `\linespread{1.05}`. *Rationale:* this brings the line to an estimated 70–80 characters (criterion A9) and creates the side whitespace the brief asks for. It costs roughly 10 % more pages, which the page budget absorbs. *Re-measure after the change.*
- **P1: chapter opener.** Sink the title to about 30 % of the page height. Show the chapter number as a large Pagella old-style numeral in `gold`. Champagne would not do even at display size, because 2.91:1 is below the 3:1 large-text threshold. The numeral is followed by a short centred or left rule, the title, and an optional one-sentence **chapter epigraph or abstract** slot (`\chapterlede{…}`) in italic `taupedeep`. *Rationale:* this is the hallmark of luxury-publication typography, and it gives every chapter a consistent entrance.
- **P12 (D10): a unified heading system.** All headings in Pagella and `ink`:
  - `\section`: `\Large`, number in `gold`.
  - `\subsection`: `\large` **italic**, in `ink` (or small caps with tracking).
  - `\subsubsection` and `\paragraph`: run-in small caps.
  - Set `\titlespacing` explicitly at every level.
  
  *Rationale:* one typeface family for the hierarchy, no headings lighter than the body, and a defined level 3.
- **P13: styled table of contents** with `titletoc`. Chapter entries in small caps with right-aligned page numbers in `gold`, section entries indented, and leaders removed or made very light. *Rationale:* the TOC is the second page the reader sees, and the `report` default clashes with the brief.

### Priority 3: floats and data display

- **P9: a shared matplotlib style module**, `scripts/graphs/ivory_style.py` (plus an `ivory.mplstyle` that it loads). It should:
  - define the class palette **once**, as a mapping copied from the class tokens, with a unit test that parses `diamonds.cls` and fails if the hex values drift;
  - provide a categorical order for data series: `ink`, `gold`, `taupedeep`, a muted sage or slate for a fourth series if it is needed, and champagne only for fills or highlighted areas (fill opacity at least 3:1 against ivory for lines);
  - set the font to TeX Gyre Heros, loaded by file path from the MiKTeX tree (with the same fallback-and-warn rule as the class), and embed it with `pdf.fonttype 42`;
  - set the sizes for a 140 mm text width (`figure.figsize` 5.5 in × 3.4 in, ticks 8pt, labels 9pt, titles off because the caption carries the title);
  - turn off the top and right spines, use light horizontal gridlines in pearl only, set the axes background to transparent so that it inherits ivory or white, and save PDF only (`savefig(..., format="pdf", bbox_inches="tight")`);
  - expose `apply_ivory_style()` and `save_ivory(fig, name)`, which writes only to `graphs/`.
  
  *Rationale:* graphs look like part of the publication rather than default matplotlib, and the palette has a single source of truth. **Prerequisite:** the installation of matplotlib is still in `docs/approval-queue.md` (see `scripts/graphs/README.md`).
- **P3 (D15): figure style.** `\ivoryfigure` gains a `keepaspectratio` height cap (`0.45\textheight`), an optional **short caption** for the List of Figures, and an optional `\figsource{…}` line (`\footnotesize` `taupedeep`, "Source: …" or "Generated by `scripts/graphs/x.py` from …") under the caption. *Rationale:* provenance is visible in the report itself, which supports the no-fabrication rule.
- **P4 (D5): table number alignment and gaps.** Load `siunitx` and document `S` columns. Set `\aboverulesep=0pt` and `\belowrulesep=0pt` with an `\extrarowheight` pad, so that zebra rows meet the booktabs rules without gaps. Give the header row a bold small-caps style. Add a `\tablenote{…}` or source line below the table. *Rationale:* economic tables full of prices and percentages must align on the decimal point to be readable and credible.
- **P5: table variants.** `ivorytable` takes an optional placement and an optional width-filling variant (`ivorytable*` using `tabularx`). A multi-page `ivorylongtable` uses `longtable` with a repeated header. *Rationale:* this prevents overfull boxes (A4) without ad hoc fixes in chapters.
- **P14: List of Figures and List of Tables**, styled like the TOC, placed after the contents and included in the bookmarks. *Rationale:* this is standard for an academic report with several figures, and it is one line in `main.tex` once the class styles it.

### Priority 4: editorial flourishes (only after P0–P14)

- **P7: executive-summary layout.** A `\begin{executivesummary}` environment: a one-page starred chapter with a wider measure inside a pearl panel or between rules, a 3–5-item "key findings" list in a two-column grid, and a "decision at a glance" slot for the DDI outcome. *Rationale:* decision-making readers read this page first. **Content rule:** the environment supplies only the layout. Every finding in it must cite chapter sections that carry the sources (no fabrication).
- **P8: pull-quote and a refined `ivorybox`.** `\pullquote{…}` in italic Pagella `\large`, `ink`, with a gold hairline above and below, and no frame. Redesign `ivorybox` with a left-rule-only style and tracked uppercase label (`\textls[80]`). Add a breakable variant through `tcolorbox` (`breakable`) for longer definitions. *Rationale:* this is the magazine vocabulary of the brief. Pull-quotes must repeat text from the body, never introduce new claims.
- **P6: full-bleed title banner** with `eso-pic` or `tikz` `remember picture, overlay`: a gold band 14–18 mm high across the full page width, and the course and team shown once (D11). *Rationale:* a band reads as identity, whereas a text-width box reads as a form field.

---

## 4. Design defects found by reading the class (ranked)

| Rank | ID | Lines | Defect | Severity | Fix in |
|---|---|---|---|---|---|
| 1 | D1 | 155–157 | Title banner: ivory text on champagne is 2.91:1, at `\small` small caps. This is the first thing a reader sees. | High | class (P0) |
| 2 | D2 | 114, 120, 129, 133, 136, 138–139, 209 | Champagne used for **small text** (chapter label, section numbers, page numbers, caption labels, `ivorybox` label): 2.51–2.91:1. Links and citations at `champagne!80!black` are 4.33:1, so they also fail narrowly. | High | class (P0) |
| 3 | D3 | 122, 127–128, 163, 169–172, 200, 219 | Taupe used for small or medium text: 3.60:1 on ivory and 3.10:1 on pearl. The subsection heading (122) is also lighter than the body, which inverts the hierarchy. | High | class (P0, P12) |
| 4 | D4 | 198–200 | `\needsource` discards its argument (no list of what is pending), has no `\unskip`, and no `final` mode turns it into an error, so the V4 gate relies on a warning. | High (integrity tooling) | class (P10) |
| 5 | D7 | 105–109 | `unicode-math` is loaded without `amsmath` first. If a chapter or the preamble later loads `amsmath` (likely for DDI equations with `eq:` labels), the option clash and redefinition issues appear. Load `amsmath` in the class before `unicode-math` (in both branches). | Medium-high | class |
| 6 | D6 | 70, 138–139 | `hyperref` has no PDF metadata and no bookmark options, and the link colours stay on in `[print]`. | Medium | class (P11) |
| 7 | D5 | 181–182 | `\rowcolors` with booktabs probably leaves uncoloured strips beside `\midrule`/`\bottomrule` (*verify*). There is no width control (overfull risk), no placement override, and no numeric alignment. | Medium | class (P4, P5) |
| 8 | D8 | (absent) | No widow or club penalties, no `\linespread`, and a 158 mm measure (an estimated 85–95 characters per line). | Medium | class (P2) |
| 9 | D16 | 82 | `\color{ink}` set once in the preamble. LaTeX's `\normalcolor` (used by the output routine and some float or footnote code) is still black, so some text may print in `#000000` rather than charcoal (*verify* in the PDF). Prefer redefining `\normalcolor` to `\color{ink}` in `\AtBeginDocument`. | Medium | class |
| 10 | D10 | 119–122 | No `\subsubsection` or `\paragraph` style; the serif and sans hierarchy is inconsistent. | Medium | class (P12) |
| 11 | D9 | 114, 127, 156 | Small caps in Heros depend on the font's `smcp` feature. *Verify* in the log that there is no `m/sc undefined` substitution. | Medium (*verify*) | class |
| 12 | D12 | 128 | `\leftmark` is empty or stale on starred chapters set with only `\addcontentsline` (the Abstract), and long titles are not truncated. | Low-medium | class (`\markboth` in a starred-chapter helper, or a short-title option) |
| 13 | D15 | 187–191 | `\ivoryfigure` has no height cap, short caption, or source line. | Low-medium | class (P3) |
| 14 | D14 | 136, 180, 190 | Caption position is not declared to the caption package (`position=top` for tables), so the above/below skip is guessed automatically. | Low | class |
| 15 | D11 | 157, 169–170 | Course and team are printed twice on the title page. | Low | class (P6) |
| 16 | D13 | 131 | Header hairline is pearl on ivory (1.16:1), effectively invisible. The `\headrule` redefinition also omits fancyhdr's `\vskip-\headrulewidth`. | Low | class (use champagne at 0.3 pt) |
| 17 | D17 | 209 | Uppercase `ivorybox` label without letter-spacing looks cramped. | Low | class (P8) |

**Outside the class (production, not design):** `main.tex` lines 26–31 `\include` the chapters `04-environment-ethics` to `09-conclusions`, but `chapters/` currently holds only `00`–`05` (with `04-decision-making` and `05-conclusion`). `main.tex` is uncommitted in the working tree, so this may be work in progress. If it is not, `\include` prints "No file …" warnings and the build silently lacks five chapters. I am reporting this to the orchestrator for the Detector and Fixer; I have not acted on it.

---

## 5. Disagreements with the brief or the current choices

### 5.1 Ivory backgrounds and print
The `screen` default (line 81) paints every page ivory **to the edge**. On a laser or inkjet printer this either prints a tinted full-bleed rectangle with a white unprintable margin (wasteful, and the edge looks cheap) or is dropped by the printer driver. The ivory is right **on screen**. For anything printed or submitted as a "document", ivory should come from the **paper**, not the toner.
- **Position:** keep `screen` as the default for the PDF that is read on screen, but make `[print]` remove *all* page colour, link colour and tints (P11). Confirm with the humans which variant is the **submission** file, and build both if needed (a `build.ps1` flag, owned by the build script).
- Grayscale check: champagne's luminance (0.29) is close to taupe's (0.22), so in black-and-white print the two accents collapse into one grey. Hierarchy must therefore never rely on hue alone; P12 uses typeface style and size, not colour.

### 5.2 Is `[source pending]` too discreet or too loud?
**It is in the wrong place on that scale for each audience.** For the *authors* during V1–V3 it is too discreet: 8pt taupe superscript at 3.60:1 is easy to overlook when proofreading, and its argument is not recorded anywhere (D4). For a *reader* of a submitted draft it is the right tone: it looks like an editorial mark and not like a citation.
- **Position:** keep the discreet in-text look (with `taupedeep` so it is legible at 8pt), and make it **loud in the tooling instead**. Log every occurrence with its argument and page, add an optional `\listofpendingsources` page in drafts, and make it a hard error under `final`. A loud red marker would teach the team to judge the page by its colour; a hard gate is more reliable.

### 5.3 Palatino with Helvetica
Heros (a Helvetica design) is neutral and corporate. The Ivory Elegance references (jewelry houses and luxury editorial) typically use **one** refined serif family, with small caps and italics for hierarchy, and a sans, if any, only for captions or data.
- **Position:** keep Heros for **captions, tables and graphs** (data voice), but move the running header, the chapter label and the subsection headings to Pagella small caps or italic (P12). Do not add new font families. TeX Gyre ships with MiKTeX and needs no installation or approval.

### 5.4 Champagne as a text colour
The brief says "restrained gold accents". The current class uses champagne for five kinds of text. The stated intent is right, but the implementation over-uses it.
- **Position:** keep champagne for **rules and ornament only**, and add a deeper `gold` for any text that has to be gold (P0). This is more restrained *and* more legible.

### 5.5 Zebra rows in `ivorytable`
Alternating pearl rows are a spreadsheet idiom. Luxury and academic tables usually rely on booktabs whitespace alone, and the zebra (about 1.07:1) is too faint to help reading anyway.
- **Position:** make zebra striping **off by default** and opt-in through a key (for example `zebra=true`) for wide tables with many rows. This is a reversible decision for the Fixer, through the version workflow.

---

## Summary

The v0.4 class is a sound, well-documented foundation. The palette, the Pagella text face, the chapter rule, the booktabs tables and the integrity hooks (`\needsource`, the citation guard, font-fallback warnings) are all on brief. Its main weakness is **legibility of the accent colours**:
- Taupe on ivory is **3.60:1** and **fails 4.5:1** for small text.
- Champagne on ivory is **2.91:1**, which fails even the 3:1 large-text threshold. Champagne is used for page numbers, caption labels and the title banner.
- Charcoal on ivory is excellent at **13.51:1**.

The page is also set on a wide 158 mm measure that works against the "elegant whitespace" brief.

**Top 3 recommendations**
1. **P0, accessible accent tokens.** Add `gold #8A6A3A` (4.71:1) and `taupedeep #6E665E` (5.31:1). Restrict champagne to rules and ornament, and add a unit test that checks every declared text pair is at least 4.5:1.
2. **P2 + P1 + P12, page architecture.** Narrow the measure to about 140 mm with `\linespread{1.05}` (target 60–80 characters per line), add a sunk chapter opener, and adopt a single Pagella-based heading hierarchy with a defined level 3.
3. **P9 + P10, one source of truth for graphs and integrity.** Add a shared `scripts/graphs/ivory_style.py` that takes its palette from the class (enforced by a test, vector PDF only, Heros, at least 8pt), and a `final` class option that turns any remaining `\needsource`/`\todo` into a build error while logging every pending source with its argument.

All three are changes to `diamonds.cls` (with a version bump and a changelog entry) or to the shared graph-style file. None needs edits in the chapters.
