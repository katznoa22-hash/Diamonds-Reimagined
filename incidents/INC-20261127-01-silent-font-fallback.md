# INC-20261127-01: Silent font fallback (TeX Gyre never loaded, latent since class v0.1)

| Field | Value |
|---|---|
| Status | resolved (fix committed in `2538a08`, class v0.3; status line updated 2026-11-29. Originally: fix in the working tree; not yet committed) |
| Severity | medium (the deliverable used the wrong typefaces while the docs said otherwise; no data loss, nothing published) |
| Detected by | detector (finding F4, prompt 04) |
| Detected at | 2026-11-27, between 12:24:34 (Detector build start) and 12:28:18 (first Fixer command). Exact time unknown. |
| Affected files | `diamonds.cls` (font block), `output/main.pdf` (every build before v0.3), `docs/cls-changelog.md` (v0.1 entry), `docs/environment-check.md` ("Fonts" row) |
| Related commits | `f7f1e6f` and `26ccd1e` (both made before detection). Whether `f7f1e6f` contains the `\IfFileExists` font block is **unverified**: this investigation could not run `git show` (see "Investigation limits"). The v0.3 fix is uncommitted: `git status` at session start shows ` M diamonds.cls`. |

## Summary
From class v0.1 until v0.3, `diamonds.cls` decided whether to load TeX Gyre with `\IfFileExists{texgyrepagella-regular.otf}`. That test always took the fallback branch, and the fallback raised no warning, so every build used Georgia/Calibri. Meanwhile `docs/cls-changelog.md` and `docs/environment-check.md` said TeX Gyre was in use. The setup verification in prompt 01 did not catch the problem.

## Timeline
| Time (local, +0200) | Event | Source |
|---|---|---|
| 2026-11-26 (time unknown) | Prompt 01: the class loads TeX Gyre by file name behind `\IfFileExists`. The initialization build is declared successful. | `docs/environment-check.md`; orchestrator brief |
| 2026-11-26 (time unknown) | The orchestrator's prompt-01 verification greps the log for "texgyre", finds no lines, and does not treat the absence as a failure. | Orchestrator brief only. **Unverified**: no record of this grep exists in the repository, and `output/guard-audit.log` starts at 2026-11-26T23:43:00. |
| 2026-11-27 00:06:44 | Orchestrator runs `.\scripts\build.ps1` before the initial commit. | `output/guard-audit.log` line 73 |
| 2026-11-27 00:07:53 | Commit `f7f1e6f` (initial). | `.git/logs/HEAD` (epoch 1795730873 +0200, converted by hand) |
| 2026-11-27 12:22:28–12:22:46 | Orchestrator edits `diamonds.cls` (v0.2) and `main.tex`. | `output/guard-audit.log` lines 90–96 |
| 2026-11-27 12:24:34 | Detector runs `.\scripts\build.ps1` (allow-readonly). | `output/guard-audit.log` lines 100–103 |
| 2026-11-27 (after 12:24:34) | Detector reports F4: TeX Gyre never loaded; microtype used 'Georgia'/'Calibri'. | `docs/agent-runs/2026-11-27-multi-agent-delegation.md` step 1 |
| 2026-11-27 12:28:18 | Fixer greps `output/main.log` for `Georgia\|Calibri\|Consolas`, among other terms. | `output/guard-audit.log` line 134 |
| 2026-11-27 12:29:29–12:29:48 | Fixer edits `diamonds.cls` (4 edits) and `docs/cls-changelog.md`. | `output/guard-audit.log` lines 141–145 |
| 2026-11-27 12:30:38 | Orchestrator rebuild **fails** because of an unrelated regression in the same Fixer change set (see INC-20261127-02). | `output/guard-audit.log` line 151; delegation doc step 3 |
| 2026-11-27 12:33:36 | Orchestrator rebuild succeeds. The log shows TeX Gyre font families. | `output/guard-audit.log` line 161; `output/main.log` |
| 2026-11-27 (after 12:34:16) | Detector, resumed, independently reports "F4 and F7 **verified fixed**". | Delegation doc step 7 |

## Evidence
`docs/cls-changelog.md`, v0.1 entry (the claim that turned out to be false):
> - First class: Ivory Elegance palette, TeX Gyre fonts, chapter/section styles, ...

`docs/environment-check.md` (prompt 01), "Tool verification" table and setup note:
> | Fonts | ✅ OK | TeX Gyre Pagella / Heros / Cursor (MiKTeX) |

> 2. Looking up TeX Gyre fonts by family name triggered failed MiKTeX font-generation attempts. Fixed by loading the fonts by file name.

Detector finding, as recorded in `docs/agent-runs/2026-11-27-multi-agent-delegation.md`, step 1:
> **F4 TeX Gyre never loaded: microtype used 'Georgia'/'Calibri'**

The pre-fix `output/main.log` no longer exists because every build overwrites it. The original microtype lines that named Georgia/Calibri **could not be quoted**. The only record of them is the Detector's report above.

`docs/cls-changelog.md`, v0.3 entry (the Fixer's statement of the cause):
> **Fonts (F4):** TeX Gyre Pagella, Heros, and Cursor are detected with fontspec's `\IfFontExistsTF` (searches font paths) instead of `\IfFileExists` (TeX input paths only, so the fallback was always taken). The Georgia/Calibri/Consolas fallback remains but now emits a class warning.

Current `diamonds.cls`, lines 91–95:
```latex
\IfFontExistsTF{texgyrepagella-regular.otf}
  {\setmainfont{texgyrepagella}[Extension=.otf,UprightFont=*-regular,
     BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]}
  {\ClassWarningNoLine{diamonds}{TeX Gyre Pagella not found; falling back to Georgia}%
   \setmainfont{Georgia}}
```

Current `output/main.log` (post-fix build), verbatim:
```
12:diamonds.cls: Ivory Elegance v0.3 (2026/11/27)
669:(fontspec)             Font family 'texgyrepagella(0)' created for font
704:(fontspec)             Font family 'texgyreheros(0)' created for font
739:(fontspec)             Font family 'texgyrecursor(0)' created for font
1145:(fontspec)             Font family 'texgyrepagella-math.otf(0)' created for
1373:Package microtype Info: Loading generic protrusion settings for font family
1374:(microtype)             `texgyrepagella' (encoding: TU).
```
A search of the current `output/main.log` for `Georgia|Calibri` returns **no matches**. No "not found; falling back" class warning appears either.

## Root cause
**Verified:** The font selection depended on `\IfFileExists`, which searches TeX input paths only. TeX Gyre `.otf` files sit on font paths, so the condition was always false and the fallback branch always ran. The fallback branch emitted no warning. Evidence: the v0.3 changelog entry, the Detector's F4 finding, and the post-fix log. After switching to `\IfFontExistsTF` without changing anything else in the font block, the log shows `texgyrepagella(0)` and no Georgia/Calibri.

**Hypotheses (unverified):**
- The `\IfFileExists` behaviour is taken from the v0.3 changelog and the Detector/Fixer diagnosis. This investigation did not test it in isolation, for example with a minimal document.
- The exact v0.1 source of the font block could not be read, because `git show f7f1e6f:diamonds.cls` was not possible (see "Investigation limits").
- The note that the prompt-01 verification grepped for "texgyre" comes only from the orchestrator's brief.

### 5 whys
1. **Why did the PDF use Georgia/Calibri?** The `\IfFileExists{texgyrepagella-regular.otf}` test was always false, so `\setmainfont{Georgia}` (and Calibri for sans) ran.
2. **Why was the test always false?** `\IfFileExists` searches TeX input paths, not the OpenType font paths where TeX Gyre is installed. The check didn't match how the fonts are actually found.
3. **Why did no build complain?** The fallback branch was silent: it raised no class warning and no error. A wrong-but-valid font loads without any LaTeX error, so the build "succeeded".
4. **Why didn't the prompt-01 verification catch it?** According to the orchestrator's brief, the log was grepped for "texgyre" and the absence of matches was not treated as a failure. The check looked for problems but never asserted that the expected font was positively present. (Unverified beyond the brief.)
5. **Why was there no positive assertion?** Neither the tests (`tests/test_structure.py`, `tests/test_guard.py`) nor the build script check which fonts were loaded. The staged `qa-typeset` check (`proposals/phase04/scripts/qa/qa.py`, `check_typeset`) looks only for `Missing character` and has no expected-font check. So documentation claims ("TeX Gyre fonts", "Fonts ✅ OK") were recorded without any automated evidence behind them.

## Resolution
- Fixer, class v0.3 (`diamonds.cls` lines 87–110): `\IfFileExists` replaced by `\IfFontExistsTF` for Pagella, Heros, and Cursor. Each fallback now emits `\ClassWarningNoLine`. Math (F7) moved to `unicode-math` with TeX Gyre Pagella Math, again with a warned fallback.
- Verified by the orchestrator's rebuild at 12:33:36 (log excerpt above) and by the resumed Detector ("F4 and F7 **verified fixed**", delegation doc step 7).
- Not yet committed: `diamonds.cls` is modified in the working tree.
- Still open: `docs/environment-check.md` (row "Fonts ✅ OK") and the v0.1 changelog line describe the pre-fix state inaccurately. This investigator may write only in `incidents/`, so they were not changed. The orchestrator should consider adding a correction note.

## Prevention (proposed, not applied)
- [ ] **Test / QA check:** extend `check_typeset` in `proposals/phase04/scripts/qa/qa.py` (staged, protected once applied) with a *positive* font assertion:
  - FAIL if `output/main.log` lacks `Font family 'texgyrepagella(0)' created`, or the equivalents for `texgyreheros(0)` and `texgyrecursor(0)`;
  - FAIL if the log contains `Class diamonds Warning: TeX Gyre .* not found` or a microtype line naming `` `Georgia' ``, `` `Calibri' ``, or `` `Consolas' ``.
  Add a matching regression test to `proposals/phase04/tests/test_qa.py` with two synthetic log fixtures (TeX Gyre loaded vs. fallback). This needs human approval (protected paths, A11).
- [ ] **Rule in `CLAUDE.md`** (proposal): "A verification that greps for an expected string must fail when the string is absent. A missing expected match is a failure, not a pass." Also: "Documentation may state that a component is in use only with log evidence quoted or referenced."
- [ ] **Agent prompt update** (`.claude/agents/detector.md`, proposal): add a standard check that compares the fonts loaded in `output/main.log` with those documented in `docs/cls-changelog.md`.
- [ ] **Class design** (for the Fixer, under the reproducibility rule): consider making the font fallback an error, or a warning that `qa-typeset` escalates to FAIL in final mode, so a silent substitution can't recur.

## Investigation limits
- The Bash tool was denied for this investigator in this session. The guard rejected both `git log --format='%h %ad %s' --date=iso && git diff --stat` and `git -C <repo> log --format="%h %ad %s" --date=iso` (`output/guard-audit.log` lines 163–164). Evidence was gathered with Read/Grep/Glob only. Commit times come from `.git/logs/HEAD`. No `git diff` or `git show` output was available.
- The pre-fix log was overwritten by later builds.

## Lessons learned
- A successful build is not evidence that the intended fonts loaded. Font substitution produces no error.
- Every fallback path should be loud. A silent fallback turns a configuration bug into a latent one.
- Verification needs positive assertions ("X is present"). Checking only that no errors appear can't detect a wrong-but-valid outcome.
