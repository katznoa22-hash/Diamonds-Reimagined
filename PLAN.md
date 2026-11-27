# PLAN: Diamonds Reimagined

Four-version roadmap (prompt 04). Each version ends with a QA gate, a Red Team review where noted, a local commit through `safe-commit`, and (once a remote is approved) a push through `safe-push`.

## V0: Infrastructure (complete, 2026-11-27)
Repository, Ivory Elegance class v0.3, LuaLaTeX + Biber build, IEEE style, 8 QA skills, multi-agent roles, guard hook, safe Git scripts, plotting stack, documentation (prompts 01–05).
**Exit criteria:**
- ✅ LuaLaTeX build and QA skills operational (verified in prompt 05)
- ⚠️ Clean-clone build: see `docs/agent-runs/2026-11-27-final-infrastructure-verification.md` §6
- ⚠️ Known open item that **doesn't block V1**: the Fixer can't build by itself yet (A15); the orchestrator rebuilds instead.

## V1: Expert committee, PRD, research, first draft
- Convene the expert committee (domain, economics, decision science, LaTeX/typesetting) as agent roles. Their real review outputs are saved in `docs/agent-runs/`.
- Write the full PRD: research questions, chapter requirements, page budget (≥ 25 pages total), source plan.
- Research: collect and verify sources, and add them to `references.bib` with IEEE fields.
- First draft of all chapters, with `\todo{}` markers where evidence is still missing.
- **Gate:** `qa-super` passes with no FAIL (warnings allowed), and the Detector has no blockers.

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
