# TODO

Updated 2026-11-27 (prompt 04). Owner is "human" when automation is blocked from doing the task.

## Blocked: needs human action (see `docs/approval-queue.md`)
- [ ] **Apply `proposals/phase04/`** (human): LuaLaTeX build script, the 8 QA skills, the updated build-report skill, the IEEE smoke-test fixture, the QA tests, the `CLAUDE.md` update, and the settings and guard allowlist additions for `scripts/qa/qa.py`. *(A11)*
- [ ] After applying: run `.\scripts\build.ps1` and confirm that `output/main.log` starts with `This is LuaHBTeX`. *(R2)*
- [ ] Verify the build on a clean clone. *(R13, A12)*
- [ ] Install `gh` and create the **private** repository, then create `.claude/approved-remote.json`. *(A1, A2)*
- [ ] Add Avital as a collaborator. *(A3)*
- [ ] Install matplotlib, numpy, and pandas. *(A4)*
- [ ] Decide whether to enable Agent Teams (an experimental setting, needs a restart). *(A13)*

## V0 leftovers
- [x] Fix the biblatex "rerun Biber / undefined references" warning with zero citations: class v0.3, verified by the Detector for the zero-citation case.
- [ ] Verify the v0.3 bibliography wrapper **with** citations: the first real `\cite`, plus the smoke test (Detector: untested path).
- [ ] Apply the incident prevention items from INC-20261127-01/02 that aren't yet in the proposals: a `\nocite` smoke case, and the rule that an "unverified" Fixer change blocks further fixes.
- [ ] Run `qa-super` once the skills are installed, and record its real output in `docs/agent-runs/`.

## V1 (don't start until V0 is closed)
- [ ] Expert committee and full PRD
- [ ] Source collection and verification
- [ ] First draft of chapters 1–5
