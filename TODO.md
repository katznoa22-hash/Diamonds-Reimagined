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

## V1 (2026-11-27)
- [x] AI expert committee and full PRD with measurable acceptance criteria
- [x] First draft of all chapters (00–09), compiled with LuaLaTeX
- [x] DDI conceptual foundation and a code-generated structure figure
- [x] Research protocol, evidence register (topic level), search plan
- [x] Detector checkpoint, then the Fixer cycle (see `docs/agent-runs/2026-11-27-v1-qa-checkpoint.md`)
- [ ] **Source collection and verification: blocked (no web access), moved to V2 (A19)**

## V2 (next): see the work packages in `PLAN.md`
- [x] WP1 research for technology and grading (Avital; completed by Noa 2026-11-29, D82): FTC cited, DOIs/pages via Crossref. V3: independent sources, remaining ch. 2 markers. Was:: **in progress, 2026-11-28.** 5 GIA *Gems & Gemology* sources verified; ch. 2 cites them (7 register rows). Open: FTC 16 CFR 23.12, page ranges/DOIs (S2–S5), independent non-GIA sources, remaining ch. 2 `\needsource` markers (mining, 4Cs, inscription, N aggregation, Si defect, screening error rates)
- [x] A23: `colortbl` installed on Avital's workstation; build 73 pp, `qa-super` 0 FAIL / 17 WARN (2026-11-28)
- [x] A22: guard audit regression test installed (`tests/test_guard_audit.py`)
- [x] WP2 research for economics, consumers, and environment, plus datasets (Noa, 2026-11-29): 10 verified sources, KP dataset, critical review agendas ch. 3–4. V3: USGS (A24), price/cost/resale series, gem LCA
- [x] WP3 DDI implementation, scenarios, sensitivity analysis (Noa)
- [x] WP4 economic graphs from verified data (Noa, 2026-11-29): KP production graph; price graphs → V3 (no verified price data)
- [x] WP5 class v0.5 (Noa, 2026-11-29, v0.5.0): accessible colours (taupe 3.60:1 and champagne 2.91:1 fail 4.5:1), text block, headings, `final` option (Avital)
- [x] WP6 condense to 30–36 pages (35 pp); *Evidence Base and Critical Review* (Noa, 2026-11-29)
- [x] WP7 OQ1–OQ3 resolved (D79–D81, 2026-11-29)
- [x] Rename C5 to "Audience acceptance" everywhere (V2)
- [x] DDI implemented in Python with illustrative scenarios, sensitivity, robustness (V2, WP3)
- [x] A20 resolved (D72): WebFetch approved per fetch. Still to do for WP2 (Noa): verify the candidate sources in `docs/research/verified/*.md` and replace `\needsource` markers
- [x] **A21: install `proposals/v2/tests/test_ddi.py`** as `tests/test_ddi.py` (2026-11-29, D77–D78)
- [x] Wire `references/economics.bib`, `environment.bib` into `main.tex` (2026-11-29); `methods.bib` doesn't exist yet
- [x] *Evidence Base and Critical Review* section (`sec:evidence-base`, ch. 8, 2026-11-29)
- [x] V1 QA residues: ch6 C4 grade wording aligned with ch4 levels; H2 now referenced (2026-11-29)
- [x] Overfull lines: 0 in the V2 build (2026-11-29)
- [ ] V1 QA residues: ch6:60 C4 grade wording; 3 older unmarked claims (ch3:159-160, ch3:324, ch4:156-158); H2/H6 references; a1 figure label spacing; Table 6.1 float placement
## V3 (Avital, 2026-11-29; see PLAN "V3 status")
- [x] Red Team review (RT3-01…14) and fixes; incidents INC-20261129-01/02
- [ ] **A25:** owners decide on history rewrite for the redacted identifiers
- [ ] **A26:** human verification of paywalled methods sources (ch. 6–7 markers)
- [ ] **A27:** apply `proposals/v3/check_repo-home-path.md`
- [ ] EV1: 64 → ≤ 5 `\needsource`; EV3: 17 → ≥ 25 verified sources (ch. 3–4 need price, cost, LCA, mining sources; A24)
- [ ] RT3-14 leftovers: remove superseded `chapters/04-decision-making.tex` and `05-conclusion.tex` (owner OK needed: deletes tracked files); FTC entries' year fields
- [ ] Nitrogen aggregation and SiV markers: Ashfold et al. 2020 (DOI 10.1021/acs.chemrev.9b00518) full text needed

- [ ] Move the "V2 plan" and "Critical Review Agenda" sections out of the chapters into PLAN and the search plan once resolved (Detector M7)
