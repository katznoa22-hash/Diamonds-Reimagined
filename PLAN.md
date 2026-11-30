# PLAN: Diamonds Reimagined

Roadmap from V0 (infrastructure) to V4 (final report), set in prompt 04. Each version ends with a QA gate, a Red Team review where noted, a local commit through `safe-commit`, and (once a remote is approved) a push through `safe-push`.

## V0: Infrastructure (complete, 2026-11-27)
Repository, Ivory Elegance class v0.3, LuaLaTeX + Biber build, IEEE style, 8 QA skills, multi-agent roles, guard hook, safe Git scripts, plotting stack, documentation (prompts 01–05).
**Exit criteria:**
- ✅ LuaLaTeX build and QA skills operational (verified in prompt 05)
- ⚠️ Clean-clone build: see `docs/agent-runs/2026-11-27-final-infrastructure-verification.md` §6
- ⚠️ Known open item that **doesn't block V1**: the Fixer can't build by itself yet (A15); the orchestrator rebuilds instead.

## V1: Expert committee, PRD, research, first draft (completed 2026-11-27, with limitations)
**Done:** expert committee (5 seats plus the QA Detector), full PRD with measurable acceptance criteria, a first draft of all chapters (78 pages, LuaLaTeX), the DDI conceptual foundation, one code-generated figure, a research protocol, evidence register, and search plan.
**Not done:** research verification. Web access was blocked, so there are **0 verified sources and 117 `\needsource` markers**. It moves to the start of V2.

The original V1 plan, for the record:
- Convene the expert committee (domain, economics, decision science, LaTeX/typesetting) as agent roles. Their real review outputs are saved in `docs/agent-runs/`.
- Write the full PRD: research questions, chapter requirements, page budget (≥ 25 pages total), source plan.
- Research: collect and verify sources, and add them to `references.bib` with IEEE fields.
- First draft of all chapters, with `\todo{}` markers where evidence is still missing.
- **Gate:** `qa-super` passes with no FAIL (warnings allowed), and the Detector has no blockers.

## V2 status (2026-11-29, prompt 13): **complete, released**
Allocation changed by the project owner (D82): Noa completed the whole V2 release, including Avital's WP1, WP4 and WP5; Avital continues in V3.

| WP | Owner | Status |
|---|---|---|
| WP1 technology research (ch. 2) | Avital (prompt 09), completed by Noa | ✅ 5 verified GIA sources (Avital); FTC definition cited (`eco-ftc16cfr2312`); DOIs and page ranges confirmed via Crossref (one end page still `TODO(source)`); ch. 2 *Critical Review Agenda* now compares sources and names the KP/FTC definition conflict. Independent non-GIA technical sources → V3 |
| WP2 economics, consumer, environment research | Noa | ✅ 10 verified sources (1 abstract-only, labelled), KP 2024 dataset, critical review agendas ch. 3–4. V3: USGS (A24), price/cost/resale series, gem LCA |
| WP3 DDI implementation and graphs | Noa | ✅ model, scenarios, 4 analysis figures, tests installed (TC3) |
| WP4 economic graphs from verified data | Noa | ✅ `kp-production-2024.pdf` from verified KP data (`scripts/graphs/kp_production.py`). No price graph: no verified price data (no fabrication; V3) |
| WP5 class v0.5 design | Noa | ✅ class v0.5.0 (D83): text colours ≥4.5:1 (VQ2), ~76 characters per line (VQ6), heading spacing, `final` option, A4 fixed; graphs regenerated with the new palette |
| WP6 condense; Evidence Base section | Noa | ✅ 35 arabic-numbered pages (VQ5 30–36); *Evidence Base and Critical Review* (`sec:evidence-base`) |
| WP7 committee decisions OQ1–OQ3 | Noa | ✅ resolved from PRD requirements and evidence (D79–D81, `sec:ddi-design-decisions`); reversible, owners may revisit |

**V2 acceptance (2026-11-29):** EV1 117 → 77 `\needsource` ✅ (lower than V1; much of the drop comes from condensation removing claims, D84); EV2 ✅; EV3 15 verified cited sources ✅; OR2, OR3 ✅; TC3 ✅; AQ2 3/3 (ch. 2–4) ✅; VQ2 ✅; VQ5 35 pp ✅; VQ6 ✅; VQ3/RP2 `qa-img` PASS ✅; `qa-super` 0 FAIL; tests OK.
**Deferred to V3 (permitted by the PRD targets, which first require them in V3/V4):** EV1 ≤ 5, EV3 ≥ 25, price/cost/resale series and graphs, gem LCA, USGS data (A24), independent technical sources.

## V2 work plan: proposed split between Noa and Avital
Each person works from their own workstation and their own Git identity (`docs/collaboration.md`). The split is a **proposal**; the owners decide. Ownership doesn't restrict reviewing.

| Work package | Proposed owner | Deliverable | Acceptance (PRD) |
|---|---|---|---|
| WP1 Research: technology & grading (E-01…E-05) | **Avital** | Verified sources in `references.bib` + evidence register; replace `\needsource` in ch. 2 | EV3–EV5 for these topics |
| WP2 Research: economics, consumers, environment (E-06…E-10) | **Noa** | Same for ch. 3–4; datasets with provenance in `data/` | EV2–EV6 |
| WP3 DDI implementation (`scripts/ddi/` or `scripts/graphs/`) + scenarios + sensitivity | **Noa** | Python model, tests, tornado and rank-stability graphs | OR2, OR3, TC3 |
| WP4 Economic graphs (price, cost, and margin series from verified data) | **Avital** | Generators in `scripts/graphs/` using `ivory_style.py` | VQ3, RP2 |
| WP5 Class v0.5 design: accessible colours, text block, heading hierarchy, `final` option | **Avital** | `diamonds.cls` + changelog | VQ1, VQ2, VQ6 |
| WP6 Condense the draft to the page budget; write *Evidence Base and Critical Review* | **both** (by chapter) | 30–36 pages | VQ5, AQ2 |
| WP7 Committee decisions OQ1–OQ3 (ethics criterion, C7, C3/C4 boundary) | **both** | Decision log entries | — |

**Order:** WP1/WP2 first, since everything quantitative depends on them. Then WP3/WP4. WP5 can run in parallel. WP6 last.

## V2: Content, original decision model, economic analysis, visuals
- Original decision model (for example multi-criteria or cost-benefit), fully specified and reproducible.
- Economic analysis on data with recorded provenance.
- Original Python graphs (`scripts/graphs/` → `graphs/`). This needs matplotlib (A4).
- Visual enhancement through the class: tables, figures, banner and footer refinements, with version bumps logged in `docs/cls-changelog.md`.
- **Gate:** `qa-super` passes; `qa-img`, `qa-table`, and `qa-code` report no FAIL.

## V3: Red Team, incident investigations, corrections
- Full Red Team review of credibility, sources, decision logic, data, and graphs.
- Investigate every `critical`/`high` finding in `incidents/`.
- Corrections follow the **reproducibility rule**: fix the responsible Skill or CLS, regenerate, then run regression tests.
- **Gate:** Red Team verdict `ready` or `ready with fixes`, and every incident is resolved or accepted.

### V3 status (2026-11-29, Avital, prompts 14–15): **gate met** (Red Team and final detector QA "ready with fixes"; fixes applied)
| Item | Status |
|---|---|
| Red Team review at `ea10773` | ✅ verdict "ready with fixes"; RT3-01 to RT3-14 (`docs/agent-runs/2026-11-29-v3-red-team.md`) |
| High findings → incidents | ✅ INC-20261129-01 (personal identifiers; **closed as accepted risk**, A25, D94), INC-20261129-02 (tornado text; resolved). Every incident is resolved or accepted, so the V3 gate is formally complete |
| Corrections (reproducibility rule) | ✅ RT3-01 generator macros; RT3-04/05/07/08/09/10/11/12/13 text; RT3-06 non-GIA source; RT3-03 applied (A27, D92); RT3-14 partly (stubs removed, A17; FTC year fields left) |
| Privacy and reproducibility decisions | ✅ A16 closed (email configuration retained, D95); A12 clean-clone build verified at `73a80e6` (R13/RP1, D96) |
| EV1 `\needsource` ≤ 5 | ✅ 77 → 0 (unverifiable claims stated as labelled assumptions A1–A8 or as the authors' framework, D90) |
| EV3 verified cited sources ≥ 25 | ✅ 25 (10 added in V3; 3 at abstract level; YouGov qualitative only, EV6); A26 via open-access alternatives (D91); A24 USGS still blocked (HTTP 403) |
| Build / QA | ✅ LuaLaTeX, 35 arabic / 39 total pages (VQ5; 40-page target); `qa-super` 0 FAIL; IEEE smoke test built; tests OK |
| A27 / A17 | ✅ A27 applied (D92); A17 done: stubs removed by Avital |

## V4: Final professional report and submission
- Final typesetting pass (`qa-typeset`: no overfull boxes, no undefined references, ≥ 25 pages).
- No `\todo{}` left (`FINAL=1` test).
- A clean-clone reproducible build.
- Submission package, final commit, and push to the approved remote.
- **Gate:** every row in `docs/traceability.md` is verified.

### V4 status (2026-11-29, Avital, prompt 17)
| Criterion | Result |
|---|---|
| `qa-typeset`: no overfull boxes, no undefined references, ≥ 25 pages | ✅ 0 overfull, 0 undefined, 36 arabic-numbered / 40 total pages |
| No `\todo{}` (`--final`) | ✅ `qa-super --final` 0 FAIL (14 WARN: long lines in protected files) |
| PRD EV1 = 0, EV3 ≥ 30, EV7, EV8, EV10 | ✅ 0 markers; 30 verified cited sources; FTC years and GIA pages added; Red Team spot checks; AI-assistance disclosure (ch. 1) |
| VQ1, VQ5, TC1, TC2 | ✅ 0 overfull; 36 pages; `--final` 0 FAIL; 0 undefined references or reruns |
| Clean-clone reproducible build (RP1/R13) | ✅ at `73a80e6` (D96) and re-run on the V4 commit `a59d9da`: build, smoke test, tests, `qa-super --final` 0 FAIL (`docs/agent-runs/2026-11-29-clean-clone.md`) |
| `docs/traceability.md` rows | ✅ re-verified by the passing test suite and `check_repo` (V4 note in the file) |
| Visual refinement | ✅ class v0.6.0 cover emblem; Figure 2.1 (HPHT vs CVD); merged Table 3.1 |
| Submission package | ✅ superseded by prompt 19: the tracked `submission/Diamonds-Reimagined-noavital.pdf` (D107) |
| Remaining human items | A24 (USGS download), A28 (QA proposal), A15 and optional items |
| Submission closure (prompt 19, within V4) | ✅ lecturer documents re-audited (`docs/assignment-compliance.md`); final PDF tracked in `submission/`; `SUBMISSION.md`; byte-reproducible PDF (class v0.6.2, D108); README current |
| Final audit and maintenance patch (prompts 20–21, Noa's workstation, within V4) | Audit findings fixed: Fig 6.1 overlap; readable Figs 3.1 and 6.2–6.5 within the page budget; bibliography casing, date and article number; Chapter 9 overclaim; three details aligned with the recorded quotes; class v0.6.3; README with generated images; incident and collaboration records. Submission PDF replacement pending a human copy step (`docs/agent-runs/2026-11-30-v4-closure-noa.md`) |
| Editorial polish (prompt 18, within V4) | ✅ stale version wording removed; class v0.6.1 (no title hyphenation); larger figure labels; Figure 4.1 (two public-domain photographs) and Figure 5.1 (4Cs icons); disclosure states the authors' role; 36 numbered pages (D102–D105) |

## Working rules (all versions)
- Detector → Fixer → Detector re-check for every change. The orchestrator commits.
- Prompts saved verbatim in `prompts/`; decisions in `docs/decisions.md`; deferred approvals in `docs/approval-queue.md`.
- No fabricated content, data, citations, or agent evidence.
