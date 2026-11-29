# PLAN: Diamonds Reimagined

Four-version roadmap (prompt 04). Each version ends with a QA gate, a Red Team review where noted, a local commit through `safe-commit`, and (once a remote is approved) a push through `safe-push`.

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

## V2 status (updated 2026-11-29, prompt 12): **in progress; Noa's tasks complete, joint and Avital tasks open**
| WP | Owner | Status |
|---|---|---|
| WP1 technology research (ch. 2) | Avital | ⚠️ in progress (2026-11-28, prompt 09): A20 resolved (per-fetch approval); 5 verified GIA sources cited in ch. 2; build 73 pp and `qa-super` 0 FAIL after A23; ch. 2 `\needsource` 57 → 39; FTC, DOIs and independent sources open |
| WP2 economics, consumer, environment research | Noa | ✅ for V2 (2026-11-29, prompts 10–12): 10 verified sources (4 `economics.bib`, 6 `environment.bib`; 1 abstract-only, labelled) cited in ch. 3–4; KP 2024 dataset with provenance in `data/kimberley-process/`; ch. 3–4 end with a *Critical Review Agenda* (AQ2). Open for V3: USGS MCS 2026 (HTTP 403, A24), price/cost/resale series (E-06, E-07), gem LCA (E-09.24) |
| WP3 DDI implementation and graphs | Noa | ✅ `scripts/ddi/ddi_model.py`, illustrative scenarios, 4 analysis figures; ✅ A21 tests installed (`tests/test_ddi.py`, D77–D78), TC3 met |
| WP4 price graphs from verified data | Avital | ⏳ blocked on verified price data (none verified yet; KP production data available) |
| WP5 class v0.5 design (contrast, cover, typography) | Avital | ⏳ not started (reserved for Avital) |
| WP6 condense to 30–36 pp; Evidence Base section | both | ⚠️ *Evidence Base and Critical Review* written (`sec:evidence-base`, ch. 8, D76); condensation to 30–36 pp open (currently ~76 pp; needs ch. 2 from Avital and a joint cut plan) |
| WP7 committee decisions OQ1–OQ3 | both | ⏳ open: needs a joint decision by Noa and Avital |

**V2 acceptance (Noa's criteria, 2026-11-29):** EV1 117 → below V1 ✅; EV3 15 verified cited sources ✅; EV2 KP figures traceable (E-07.1, E-07.4) ✅; OR2, OR3 ✅; TC3 ✅; AQ2 ch. 3–4 ✅ (ch. 2 Avital). Open and outside Noa's sole scope: VQ2, VQ6 (WP5, Avital), VQ5 (WP6, joint), WP7.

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

## V4: Final professional report and submission
- Final typesetting pass (`qa-typeset`: no overfull boxes, no undefined references, ≥ 25 pages).
- No `\todo{}` left (`FINAL=1` test).
- A clean-clone reproducible build.
- Submission package, final commit, and push to the approved remote.
- **Gate:** every row in `docs/traceability.md` is verified.

## Working rules (all versions)
- Detector → Fixer → Detector re-check for every change. The orchestrator commits.
- Prompts saved verbatim in `prompts/`; decisions in `docs/decisions.md`; deferred approvals in `docs/approval-queue.md`.
- No fabricated content, data, citations, or agent evidence.
