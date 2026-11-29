# INC-20261127-02: Unverified Fixer change broke the build (`\pretocmd` on biblatex's `\nocite`)

| Field | Value |
|---|---|
| Status | resolved (fix committed in `2538a08`, class v0.3; status line updated 2026-11-29. Originally: fix in the working tree; not yet committed) |
| Severity | medium (build broken; caught by the orchestrator's rebuild before any commit or push) |
| Detected by | orchestrator rebuild (step 3 of the delegation chain) |
| Detected at | 2026-11-27, build started 12:30:38 (time of failure within the run: unknown) |
| Affected files | `diamonds.cls` (bibliography / `\nocite` block, now lines 51–70), `docs/cls-changelog.md` |
| Related commits | none. The broken state was never committed: the last entries in `.git/logs/HEAD` are `f7f1e6f` and `26ccd1e` (2026-11-27 00:07–00:09), both before the change, and `git status` at session start shows ` M diamonds.cls`. |

## Summary
To fix finding F1 (bibliography only when citations exist), the Fixer patched biblatex's `\nocite` with etoolbox's `\pretocmd`. That broke the first XeLaTeX pass at `\begin{document}`. The Fixer could not build or test in the session's `dontAsk` permission mode, and it reported its changes as unverified. The orchestrator's rebuild caught the failure. A resumed Detector diagnosed it, and a resumed Fixer applied a `\NewCommandCopy` + `\protected\def` wrapper, after which the build succeeded.

## Timeline
| Time (local, +0200) | Event | Source |
|---|---|---|
| 2026-11-27 12:28:18–12:28:28 | Fixer reads `main.tex`, `scripts/build.ps1`, the log, `.blg`, `.bbl`, and biblatex internals through Bash (guard: no-objection; whether the permission layer let these run is unknown). | `output/guard-audit.log` lines 134–135 |
| 2026-11-27 12:29:29–12:29:48 | Fixer edits `diamonds.cls` (4 edits; F1, F4, F6, F7) and `docs/cls-changelog.md`. | `output/guard-audit.log` lines 141–145 |
| 2026-11-27 12:29:53 | Fixer attempts `powershell -NoProfile -File scripts/build.ps1`. Guard: `no-objection`. According to the brief and the delegation doc, the command was denied by `dontAsk` mode. | `output/guard-audit.log` line 146; delegation doc step 2 |
| 2026-11-27 12:29:59 | Fixer attempts `py -m unittest discover -s tests`. Guard: `no-objection`. Denied by `dontAsk`, per the same sources. | `output/guard-audit.log` line 147 |
| 2026-11-27 (after 12:29:59) | Fixer reports every finding as "not fixed (unverified)". | Delegation doc step 2 |
| 2026-11-27 12:30:38 | Orchestrator runs `.\scripts\build.ps1`: xelatex (1/3) **fails**, exit 1. | `output/guard-audit.log` line 151; delegation doc step 3; brief |
| 2026-11-27 12:30:59 | Orchestrator runs `py -m unittest discover -s tests` (result not recorded in the repository). | `output/guard-audit.log` line 152 |
| 2026-11-27 (12:31–12:33, exact time unknown) | Detector, resumed through `SendMessage`, diagnoses that etoolbox rebuilt biblatex's `\nocite` body and recommends `\NewCommandCopy` + `\protected\def`. | Delegation doc step 4 |
| 2026-11-27 12:33:16–12:33:21 | Fixer, resumed, applies the wrapper (3 edits to `diamonds.cls`, 1 to the changelog). No build attempted. | `output/guard-audit.log` lines 157–160; delegation doc step 5 |
| 2026-11-27 12:33:36 | Orchestrator rebuild **succeeds**: 8 pages. | `output/guard-audit.log` line 161; `output/main.log` |
| 2026-11-27 12:34:16 | Orchestrator runs the tests: "33 tests, OK (1 skipped)". | `output/guard-audit.log` line 162; delegation doc step 6 |
| 2026-11-27 (after 12:34:16) | Detector, resumed: "Regression **verified fixed**". | Delegation doc step 7 |

## Evidence
Failing first pass (from the orchestrator's brief; the failing log was overwritten by the successful rebuild and **can't be re-read**):
```
Runaway definition? ->{\blx@nocite {}
main.tex:14: File ended while scanning definition of \etb@resrvda.
l.14 \begin{document}
```
The same message is independently recorded in `docs/agent-runs/2026-11-27-multi-agent-delegation.md`, step 3:
> `.\scripts\build.ps1` **FAILED**: `main.tex:14: File ended while scanning definition of \etb@resrvda.` (a regression)

The faulty construct, as given in the brief: `\AtBeginDocument{\pretocmd{\nocite}{...}{}{...}}`. The delegation doc locates it at "`diamonds.cls:59-60` (`\pretocmd{\nocite}`)". The exact pre-fix lines can't be quoted because no diff or file history was available to this investigation.

Fixer's report on verification (delegation doc, step 2):
> It **could not build or test**: its Bash commands were denied by `dontAsk`. It reported every finding as "not fixed (unverified)".

Guard audit lines for the Fixer's verification attempts (verbatim):
```
2026-11-27T12:29:53	Bash	fixer	shell	no-objection	powershell -NoProfile -File scripts/build.ps1
2026-11-27T12:29:59	Bash	fixer	shell	no-objection	py -m unittest discover -s tests
```
The project guard did **not** block these commands (`no-objection`). The denial therefore came from the session permission layer (`dontAsk`), not from the guard. The denial message itself is not recorded in the repository.

`docs/approval-queue.md`, item A14:
> Choose a permission mode for build-heavy work: in `dontAsk`, subagents' Bash form of the build (`powershell -File scripts/build.ps1`) is denied, so the Fixer can't regenerate by itself

Current `diamonds.cls`, lines 59–61 (the fix):
```latex
\AtBeginDocument{%
  \NewCommandCopy\diamonds@nocite\nocite
  \protected\def\nocite{\global\@diamonds@citedtrue\diamonds@nocite}}
```

Current `output/main.log` (post-fix), verbatim:
```
1513:Class diamonds Warning: No citations: bibliography omitted.
```

## Root cause
**Verified:** `\pretocmd` from etoolbox, applied to biblatex's `\nocite` inside `\AtBeginDocument`, made the first pass fail with `File ended while scanning definition of \etb@resrvda` at `\begin{document}`. Evidence: the error text (brief and delegation doc) names etoolbox's internal `\etb@resrvda` and biblatex's `\blx@nocite`. Replacing the patch with a copy-and-wrap (`\NewCommandCopy` + `\protected\def`), with no other change to the mechanism, produced a successful build.

**Contributing factor (verified):** the Fixer could not run its required procedure step 2, "Rebuild with `.\scripts\build.ps1` and run `py -m unittest discover -s tests`" (`.claude/agents/fixer.md`). Its Bash attempts were denied under `dontAsk` (delegation doc step 2; approval queue A14). An untested class change therefore reached the orchestrator.

**Hypotheses (unverified):**
- The specific mechanism (etoolbox retokenizing a `\nocite` whose body can't be safely rebuilt, so the patch definition runs away) is the Detector's diagnosis. This investigation did not test it with a minimal reproduction.
- Whether `\pretocmd` returned through its failure branch (the fourth argument) or broke during retokenization is unknown.

### 5 whys
1. **Why did the build fail?** The first XeLaTeX pass hit a runaway definition while etoolbox's `\pretocmd` rebuilt biblatex's `\nocite` at `\begin{document}`.
2. **Why was `\pretocmd` used?** F1 needed to know whether `\nocite` had been called. Prepending to an existing command is the usual etoolbox approach, but it depends on the target command's body being safely re-tokenizable, which was not true for biblatex's `\nocite`.
3. **Why wasn't the failure caught by the Fixer?** The Fixer's build and test commands were denied by the session's `dontAsk` permission mode. It could not run its procedure step 2.
4. **Why did `dontAsk` deny them?** In `dontAsk` mode only allowlisted commands run. The Bash form the subagent used (`powershell -NoProfile -File scripts/build.ps1`) was not allowlisted at the permission-mode level, even though the project guard had no objection (A14, D30).
5. **Why did an unverified change go on?** The workflow has no rule that a change marked "unverified" must be verified before further fixes are layered on. Here it worked as intended: the orchestrator rebuilt before committing, and the Fixer correctly labelled its work unverified. The safety net held, but verification was moved away from the agent that made the change.

## Resolution
- The Detector (resumed) diagnosed the regression. The Fixer (resumed) replaced `\pretocmd` with `\NewCommandCopy\diamonds@nocite\nocite` + `\protected\def\nocite{...}` (`diamonds.cls` lines 59–61). The change is also recorded in the v0.3 changelog ("Regression fix").
- The orchestrator's rebuild at 12:33:36 succeeded (8 pages). Tests at 12:34:16 passed ("33 tests, OK (1 skipped)", delegation doc step 6). The Detector independently confirmed "Regression **verified fixed**".
- Nothing broken was committed or pushed.

## Prevention (proposed, not applied)
- [ ] **Test:** add a class smoke test (for example alongside the staged `proposals/phase04/tests/fixtures/ieee-smoke.tex`) that compiles three minimal documents: zero citations, one `\cite`, and one `\nocite{*}`. Assert exit 0, plus the expected `No citations: bibliography omitted` warning only in the zero-citation case. The current staged fixtures contain no `\nocite` case (a search for `nocite` under `proposals/phase04/` found no matches). This needs human approval (protected `tests/**`, A11).
- [ ] **Rule in `CLAUDE.md`** (proposal): "A Fixer report marked *unverified* blocks further fixes and any commit until the orchestrator, or an agent that can build, has regenerated and run the tests. Record the verifying build in `docs/agent-runs/`."
- [ ] **Agent prompt update** (`.claude/agents/fixer.md`, proposal): "If you cannot build, keep changes to the smallest independent units, and avoid patching third-party package internals (`\pretocmd`/`\patchcmd` on biblatex/hyperref commands) without a build. Prefer copy-and-wrap (`\NewCommandCopy`)." Also: "Fix one finding per change set when unverified, so a regression can be attributed." (Here four findings were changed in one unverified batch.)
- [ ] **Permission mode (A14):** decide whether to allowlist the Fixer's Bash form of the build and test commands, or to run build-heavy phases outside `dontAsk`, so the Fixer can verify its own changes. This is a protected settings change and needs human approval.

## Investigation limits
- The Bash tool was denied for this investigator in this session (`output/guard-audit.log` lines 163–164). Evidence was gathered with Read/Grep/Glob only. No `git diff` was available, so the exact pre-fix `\pretocmd` lines are quoted from the brief and the delegation doc, not from the file history.
- The failing `output/main.log` was overwritten by the successful rebuild.
- The denial messages the Fixer received are not stored in the repository.

## Follow-up 2026-11-27 (prompt 05): Fixer still can't build; second root cause found
After phase 04 was applied, the Fixer was asked to verify its own v0.3 corrections by building. Real results:
1. First try: denied by Claude Code (`dontAsk`), because the Fixer sent a **compound** command (`cd … && powershell -NoProfile -File scripts/build.ps1; echo "EXIT=$?"`) that doesn't match the exact allow rule.
2. Second try, exact allowed command `powershell -NoProfile -File scripts/build.ps1`: **exit 1**. The cause is the **Windows PowerShell 5.1 execution policy**, not Claude Code:
   > `File …\scripts\build.ps1 cannot be loaded because running scripts is disabled on this system.` (`FullyQualifiedErrorId : UnauthorizedAccess`)
   The same happened for `-SmokeTest`. The tests ran: 43, with 1 failure, a correct `qa-infra` FAIL for the then-untracked `scripts/graphs/env_check.py`.
3. The Fixer **didn't** add `-ExecutionPolicy Bypass` or change any policy (correct: no workaround and no system change).

**Second root cause:** the subagent allow rule (applied in phase 04) uses `powershell` (Windows PowerShell 5.1, whose policy blocks scripts). The main session's builds use the PowerShell 7 tool, which can run them. This was not tested before the rule was proposed.
**Proposed resolution:** approval-queue **A15**, an allow rule for `pwsh -NoProfile -File scripts/build.ps1` (PowerShell 7). Until then, the orchestrator rebuilds after every Fixer change. **Status: open (mitigated).**

## Lessons learned
- Patching the internals of a third-party package without a build is high-risk. Copy-and-wrap is more robust than etoolbox patching for commands whose bodies you don't control.
- An agent's honest "unverified" label is a signal to verify, and it worked here. Treat it as a gate.
- Permission modes that block an agent's own verification step move risk downstream. The orchestrator's rebuild is a needed safety net, not a substitute.
