# Agent Runs: Multi-Agent Communication and Delegation Test (prompt 04, 2026-11-27)

These are real runs from Claude Code 2.1.332. The session's permission mode was **`dontAsk`**. Agent results are summarized from their actual reports, and log lines are quoted verbatim. Agent IDs are left out (internal).

## 1. What was tested
| Mechanism | Available? | Evidence |
|---|---|---|
| **Agent Teams** (teammates with direct peer-to-peer messages) | **No** | `ListAgents` showed only the one running subagent (`detector · running`) and no teammates. The experimental feature isn't enabled; enabling it needs a protected settings change and a restart (A13). |
| Spawning a subagent (Agent tool) | Yes | 5 agent launches in this phase |
| **Resuming a subagent with its context through `SendMessage`** | **Yes** | 3 sends, each answered `"Resuming agent …"`; the Detector was resumed twice and the Fixer once |
| Subagent → subagent messaging | **No** | The agents' toolsets have no `SendMessage`. Messages between agents went through the orchestrator (hub-and-spoke). |

**Conclusion:** the collaboration was real but **mediated**. The orchestrator relayed each agent's actual findings to the next agent and resumed agents with their full context. This is *not* the direct peer communication of Agent Teams.

## 2. Delegation chain (real sequence)

| # | Step | Agent | Real outcome |
|---|---|---|---|
| 1 | Inspect the build infrastructure | **detector** (spawned) | No blockers; **5 major**, 4 minor. Key findings: F1 the final pass stays at "There were undefined references" / "Please (re)run Biber" with zero citations; F3 the build script hides warnings; **F4 TeX Gyre never loaded: microtype used 'Georgia'/'Calibri'**; F6 white table rows on an ivory page; F7 Computer Modern math. |
| 2 | Fix F1, F4, F6, F7 in the CLS only | **fixer** (spawned) | Edited `diamonds.cls` (v0.3) and the changelog. It **could not build or test**: its Bash commands were denied by `dontAsk`. It reported every finding as "not fixed (unverified)". |
| 3 | Regenerate | orchestrator | `.\scripts\build.ps1` **FAILED**: `main.tex:14: File ended while scanning definition of \etb@resrvda.` (a regression) |
| 4 | Diagnose the regression | **detector** (resumed via SendMessage) | Traced it to `diamonds.cls:59-60` (`\pretocmd{\nocite}`): etoolbox rebuilds biblatex's `\nocite` body. Recommended a `\NewCommandCopy` + `\protected\def` wrapper. |
| 5 | Apply the diagnosis | **fixer** (resumed via SendMessage) | Applied the wrapper, plus a print-mode row colour (`tablebase`). No build attempted. |
| 6 | Regenerate + regression tests | orchestrator | Build **succeeded**, 8 pages; `py -m unittest`: 33 tests, OK (1 skipped) |
| 7 | Independent final verification | **detector** (resumed via SendMessage) | Regression **verified fixed**. F1 **verified fixed** for zero citations; F4 and F7 **verified fixed**; F6 correct by reading (not exercised). Still open: F2, F3, F5, F8 (informational), F9 (expected placeholders). |
| 8 | Adversarial review of the proposals | **red-team** (spawned) | See §4 |
| 9 | Incident investigation | **incident-investigator** (spawned) | See §5 |

### Log evidence after step 6 (verbatim, `output/main.log`)
```
diamonds.cls: Ivory Elegance v0.3 (2026/11/27)
Class diamonds Warning: Compiled with XeTeX. The official engine is LuaLaTeX.
(fontspec)             Font family 'texgyrepagella(0)' created for font
(fontspec)             Font family 'texgyreheros(0)' created for font
(fontspec)             Font family 'texgyrecursor(0)' created for font
(fontspec)             Font family 'texgyrepagella-math.otf(0)' created for
Class diamonds Warning: No citations: bibliography omitted.
Output written on <repo>\output\main.pdf (8 pages).
```
*(Absolute path shortened to `<repo>` for privacy: Red Team finding RT-13.)*
These strings no longer appear in the final pass: "There were undefined references", "Please (re)run Biber", "Georgia", "Calibri".

## 3. Reproducibility rule in practice
Every defect was fixed in its **responsible component** (`diamonds.cls`, with an entry in `docs/cls-changelog.md`), then **regenerated** (build) and **regression-tested** (unittest plus Detector re-verification). No output file was edited. Detector findings for the build script (F2/F3) went into the staged `proposals/phase04/scripts/build.ps1`, because that script is protected.

## 4. Red Team review (real run, target `proposals/phase04/` + planning docs)
**Verdict: "ready with fixes".** The agent read every proposal file and compared the patch anchors character by character with `guard.py` and `settings.json`; all were unique and matched. Its shell commands were denied (the guard denied a compound `cd && …` command; `dontAsk` denied `py -B -m unittest`), so its test and check results come from reading the code.

| ID | Sev. | Finding (short) | Response |
|---|---|---|---|
| RT-01 | high | LuaLaTeX `\directlua` in editable sources could run file operations during automatic builds | Fixed in proposals: guard refuses build/safe-commit/safe-push when Lua code is present; qa-infra FAIL; `-no-shell-escape`. The suggested `Edit(/diamonds.cls)` ask was **not adopted** (D41). |
| RT-02 | high | `2>&1` under `Stop` crashes Windows PowerShell 5.1 builds | Fixed: local `Continue`; exit code only |
| RT-03 | med | `apply.ps1` could stop half-applied and couldn't be re-run | Fixed: full preflight before any write; each verification step isolated |
| RT-04 | med | Replacing files could lose uncommitted edits | Fixed: refuses dirty targets |
| RT-05 | med | Proposals could change between review and execution | Fixed: apply refuses unless `proposals/phase04` is committed and unchanged (D42) |
| RT-06 | med | Allow rules missed Bash forms, the `./` spelling, and exact subcommands | Fixed in `patches/settings-1` |
| RT-07 | high | qa-cls-version can't detect a class change without a version bump | Fixed: compares with `git show HEAD:diamonds.cls` |
| RT-08 | med | qa-typeset trusted stale logs and missed some rerun signals; no smoke-log check | Fixed (adds the INC-01 design-font check) |
| RT-09 | med | Table/figure/generator check gaps | Partly fixed (`table*`, `fig:`, `OUTPUTS`, `.tex` suffix); brace-balanced captions still open |
| RT-10 | med | Smoke test only checked compilation | Fixed: asserts 3 fixture entries in the `.bbl` and the IEEE style in the log; `mwe` dependency still open |
| RT-11 | med | PRD statuses ahead of their evidence; INC-02 cited before it existed | PRD corrected. INC-02 was written by the Investigator after the Red Team had read the folder. |
| RT-12 | low-med | Reproducibility doc overstated qa-infra | qa-infra now also checks graph generators and `data/` files |
| RT-13 | med | Absolute home paths in two uncommitted files | Fixed (`<repo>`) |
| RT-14 | low | Stale notes in TODO.md and the proposal README | Fixed |
| RT-15 | low | Invisible U+200F (and Hebrew) as literal characters in `test_qa.py`; qa-bidi interpretation | Fixed (`chr()` code points); interpretation recorded (D43) |

## 5. Incident investigation (real run)
The **incident-investigator** wrote `incidents/INC-20261127-01-silent-font-fallback.md` and `incidents/INC-20261127-02-fixer-build-regression.md` (both medium, resolved) and updated the index.
- Its two git commands were **denied by the guard**: one compound `… && git diff --stat`, one `git -C <repo> log`. Neither matches the read-only allowlist, so this was correct behaviour (audit log lines 163–164). It worked from Read/Grep and `.git/logs/HEAD`, and says so in the reports.
- Its full overwrite of `incidents/README.md` triggered the overwrite guard (`ask`, so denied in `dontAsk`). It updated the index with an in-place edit, which is allowed.
- It flagged that `docs/environment-check.md` and changelog v0.1 had claimed TeX Gyre fonts. Both were corrected by the orchestrator.
- Proposed prevention, partly adopted: a design-font check in qa-typeset (adopted in the proposals), a `\nocite` smoke case (TODO), and an "unverified Fixer change blocks further fixes" rule (TODO).

## 6. Limitations observed
- In `dontAsk` mode, subagents' **Bash** commands that aren't allowlisted in their Bash form (for example `cd … && powershell -File scripts/build.ps1`) are denied. The Fixer couldn't verify its own work, which directly led to incident INC-20261127-02. The orchestrator therefore did all regeneration (A14).
- The Detector reported that in its first run, `Read` of `output/main.aux` was denied.
- No direct agent-to-agent messaging (no Agent Teams).
