# Phase 04 proposals (awaiting human review)

**Why this folder exists:** prompt 04 ran with Claude Code in **`dontAsk` mode**. Every change to a protected file was denied automatically: `scripts/*.ps1`, `scripts/*.py`, `scripts/hooks/**`, `tests/**`, `CLAUDE.md`, and **any** path containing `.claude`. In line with `CLAUDE.md` ("never work around a block"), the changes were **staged here** instead of applied. Nothing in this folder takes effect until a human runs `apply.ps1`.

Each file mirrors its target path, except `claude-skills/`, which maps to `.claude/skills/`. Claude Code also refuses writes to a `.claude` folder inside `proposals/`.

| Proposal file | Target | Kind | Purpose / requirement |
|---|---|---|---|
| `scripts/build.ps1` | `scripts/build.ps1` | replace | **LuaLaTeX** + Biber (R2). Detector F2/F3: passes repeat until settled; exit 2 if not settled; engine check; counts Class warnings; shows compiler output on errors. Red Team RT-01 `-no-shell-escape`, RT-02 PowerShell 5.1-safe. Adds `-SmokeTest`; the hardened `-Clean` is unchanged. |
| `scripts/qa/qa.py` | `scripts/qa/qa.py` | new | Backend for the 8 QA skills |
| `claude-skills/qa-*/SKILL.md` (8) | `.claude/skills/qa-*/SKILL.md` | new | Lecturer's QA skills: qa-super, qa-bidi, qa-table, qa-code, qa-img, qa-typeset, qa-infra, qa-cls-version (R12) |
| `claude-skills/build-report/SKILL.md` | `.claude/skills/build-report/SKILL.md` | replace | LuaLaTeX, exit codes, smoke test |
| `tests/fixtures/ieee-smoke.tex/.bib` | `tests/fixtures/` | new | Class + **IEEE** regression fixture (R5). Its references are **synthetic and labelled as such** |
| `tests/test_qa.py` | `tests/test_qa.py` | new | Regression tests for qa.py and the compliance infrastructure |
| `CLAUDE.md` | `CLAUDE.md` | replace | LuaLaTeX/IEEE/25 pages, **reproducibility rule (rule 8)**, QA skills, `scripts/qa/**` protected, agent communication note |
| `patches/guard-1..4.{old,new}.txt` | `scripts/hooks/guard.py` | 4 anchored edits | Read-only agents may run the 8 `qa.py` subcommands and `build.ps1 -SmokeTest`. **RT-01:** refuses any build, safe-commit, or safe-push while TeX sources contain Lua code (`\directlua`, `luacode`, …). Fixes the duplicate audit-log line (A7). |
| `patches/settings-1..2.{old,new}.txt` | `.claude/settings.json` | 2 anchored inserts | **Exact** allow rules (RT-06) for the 8 QA subcommands, the smoke build, and Bash forms of build/unittest/check_repo for subagents (A14). **Protects** `Edit(/scripts/qa/**)`. |

## Red Team review (2026-11-27) and response
Verdict **"ready with fixes"**, 15 findings (full record: `docs/agent-runs/2026-11-27-multi-agent-delegation.md` §4). Fixed in these proposals: RT-01 (Lua guard and qa-infra check, `-no-shell-escape`), RT-02, RT-03 (complete preflight before any write; isolated verification steps), RT-04 (refuses to replace files with uncommitted edits), RT-05 (apply refuses unless `proposals/phase04` is committed and unchanged), RT-06, RT-07 (class change without a version bump → FAIL), RT-08 (stale log → FAIL; shared rerun patterns; smoke-log check; **design-font check from INC-20261127-01**), RT-09 (partly: `table*`, `fig:` labels, `OUTPUTS = [...]` declarations, `.tex` double-suffix), RT-10 (asserts the 3 IEEE fixture entries in the smoke `.bbl`), RT-12, RT-13, RT-15 (test source made ASCII-only).
**Not changed, by decision:** RT-01's suggestion `Edit(/diamonds.cls)` → ask. That would stop the Fixer from fixing the class at all, which goes against the reproducibility rule, so the Lua guard is used instead (D41). Also not changed: RT-05's `Edit(/proposals/**)` → ask; the "committed and unchanged" preflight is used instead (D42). Still open: RT-09's brace-balanced caption parsing (captions with nested braces are skipped), RT-10's `mwe` dependency, and RT-15's documentation that read-only agents write to `output/qa/`.

## Status: NOT executed or tested
`qa.py`, the new `build.ps1`, the smoke fixture, and `test_qa.py` have **never been run**: `dontAsk` mode allows no command that could run them. Treat them as untested drafts. `apply.ps1` ends by running them, and those are the first real results.

## How to apply
1. Review the files above. They are committed, and `apply.ps1` refuses to run if `proposals/phase04` differs from the commit (RT-05). Run `git diff` after applying.
2. In a **normal terminal** (not through Claude), from the repository root:
   `powershell -NoProfile -ExecutionPolicy Bypass -File proposals\phase04\apply.ps1`
3. Restart Claude Code so the new settings and skills load. Then ask it to record the verification results and commit through `safe-commit`.

Rollback: every replaced file is tracked by Git (`git restore <file>`). New files can be removed by a human.
