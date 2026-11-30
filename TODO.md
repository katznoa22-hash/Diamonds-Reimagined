# TODO

Updated 2026-11-29 (prompt 17, V4). Owner is "human" when automation is blocked from doing the task. Details are in `docs/approval-queue.md`; history is in `PLAN.md` and `docs/decisions.md`.

## Done in V0 (infrastructure)
- [x] LuaLaTeX + Biber build (R2), IEEE style + smoke test (R5), 8 QA skills (R12), plotting libraries (A4), class bibliography wrapper, prompts 01–05

## V1 (2026-11-27)
- [x] AI expert committee, full PRD, first draft of all chapters, DDI foundation, research protocol, evidence register, Detector/Fixer cycle
- [x] Source verification moved to V2 (A19, superseded by A20)

## V2 (complete, 2026-11-29; see PLAN "V2 status")
- [x] WP1–WP7 (WP1 Avital with Noa; WP2–WP7 Noa, D82); A20–A23 resolved; C5 renamed; DDI implemented and tested (A21)

## V3 (complete, 2026-11-29; see PLAN "V3 status")
- [x] Red Team RT3-01…14 and RT4-01…04 fixed; incidents INC-20261129-01 (accepted, A25) and -02 (resolved)
- [x] EV1 0 markers; EV3 25 sources; A12 clean clone (D96); A16, A17, A25, A26, A27 closed

## V4 (2026-11-29, prompt 17; see PLAN "V4 status")
- [x] EV3 30 verified cited sources; EV7 hygiene (FTC years, GIA 2024 pages); EV10 disclosure; EV8 Red Team spot check
- [x] Visual refinement: class v0.6.0 cover emblem; Figure 2.1 growth routes; Table 2.1 removed, Tables 3.1/3.2 merged; 36 numbered pages
- [x] Stale status text in ch. 0, 8, 9 updated
- [x] Editorial polish (prompt 18): class v0.6.1, figure labels, Figures 4.1 and 5.1, disclosure
- [x] Submission closure (prompt 19): `submission/` PDF, `SUBMISSION.md`, README, lecturer compliance matrix, byte-reproducible PDF (class v0.6.2)

## Open, needs a human
- [ ] **A24 (optional, not a submission requirement):** place the USGS MCS 2026 Diamond and Gemstones PDFs in `data/usgs/` with `SOURCE.md` if they should be used
- [ ] **A28:** approve `proposals/v4/qa-coverimage.md` (qa-img/qa-infra read `\coverimage`)
- [ ] **A15:** let the Fixer build (`pwsh` allow rule)
- [ ] Optional: A5, A6, A8, A9, A10, A13, A18

## Open, can be automated after approval (protected files)
- [ ] INC-20261127-02 prevention: a `\nocite` smoke case; "unverified Fixer change blocks further fixes" rule
- [ ] RT-09 leftovers: brace-balanced caption parsing in qa-table/qa-img
- [ ] Shorten the 14 long lines that trigger qa-code warnings (cosmetic)

## Research beyond V4 (not required by the PRD gates)
- [ ] Verify or drop assumptions A1–A8 (`tab:economic-assumptions`); matched-grade price series (H1–H6); gem-specific LCA
- [ ] Full text of Ashfold et al. 2020 (nitrogen in diamond); peer-reviewed screening-instrument study; inter-laboratory grading consistency
- [ ] DDI: sourced inputs, human expert review, net-cost and normalization checks, κ sensitivity, all-criteria monotonicity tests
