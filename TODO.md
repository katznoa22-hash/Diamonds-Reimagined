# TODO

Updated 2026-11-27 (prompt 05). Owner is "human" when automation is blocked from doing the task. Details are in `docs/approval-queue.md`.

## Done in V0 (infrastructure)
- [x] LuaLaTeX + Biber build (R2), verified: `LuaHBTeX 1.24.0 (MiKTeX 25.12)`, 8 pages, settled
- [x] IEEE style + smoke test (R5), verified: smoke build settled
- [x] 8 QA skills installed and operational (R12); `qa-super` 0 FAIL
- [x] Plotting libraries installed and verified (A4); `requirements.txt` and `docs/workstation-setup.md`
- [x] Class v0.3 bibliography wrapper verified with citations (smoke test) and without (report)
- [x] Prompts 01–05 saved

## Open, needs a human
- [ ] **A15:** let the Fixer build (`pwsh` allow rule). Until then the orchestrator rebuilds after each Fixer change.
- [ ] **A12:** clean-clone reproducibility (if it wasn't permitted in prompt 05; see the evidence file)
- [ ] **A2 / A3:** one shared private repository for Noa and Avital → `.claude/approved-remote.json`; add Avital
- [ ] Avital's workstation: follow `docs/workstation-setup.md`
- [ ] Optional: A5, A6, A8, A9, A10, A13

## Open, can be automated
- [ ] INC-20261127-02 prevention: a `\nocite` smoke case; an "unverified Fixer change blocks further fixes" rule (protected files, so stage a proposal)
- [ ] RT-09 leftovers: brace-balanced caption parsing in qa-table/qa-img
- [ ] Shorten the 15 long lines that trigger qa-code warnings (protected safety files, so stage a proposal; cosmetic)

## V1 (next; not started)
- [ ] Expert committee and full PRD
- [ ] Source collection and verification (IEEE-complete `.bib` entries)
- [ ] First draft of chapters 1–5 (target ≥ 25 pages by V4)
