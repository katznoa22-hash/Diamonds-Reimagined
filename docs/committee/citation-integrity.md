# Committee Report: Academic Research and Citation Integrity

- **Committee member:** Academic Research and Citation Integrity expert (an AI agent role on the V1 expert committee)
- **Date:** 2026-11-27
- **Inputs read:** `CLAUDE.md`, `PRD.md` (preliminary), `PLAN.md`, `prompts/07-academic-production.md`, `references/references.bib`, `diamonds.cls` (the `\needsource` macro, v0.4)
- **Session limitation:** External research access was **blocked** (web search and fetch denied). This member verified **no** source and proposes none. Everything below is about process and criteria.

## 1. Findings on the current state

1. **No verified evidence exists.** `references/references.bib` is empty, and no source has been checked. So far the report has no factual claim that is supported by a source.
2. **The PLAN's V1 research item can't be completed in this session.** "Research: collect and verify sources" (PLAN V1) needs a web-enabled session or a human. V1 should be reported honestly as "research planned, not executed". The report must not present it as done.
3. **The marker infrastructure is in place.** `\needsource{}` prints "[source pending]" and its count is reported in the build log. At the time of review, no chapter used it yet: claims needing evidence have to be marked as drafting proceeds.
4. **There's a small inconsistency in the rules.** CLAUDE.md rule 2 says `references.bib` holds "only sources a human has checked", but it also allows `note = {UNVERIFIED}` entries. The protocol resolves it this way: UNVERIFIED entries may be staged but never cited (protocol §5.2). I recommend recording this interpretation in `docs/decisions.md`.

## 2. Recommendations

1. **Adopt the three research documents** as binding for V2 to V4: `docs/research/source-verification-protocol.md`, `docs/research/evidence-register.md`, `docs/research/search-plan.md`.
2. **Schedule a dedicated research session** with web access, or a human research block, as the **first task of V2**, before the economic analysis and the DDI weights are built. The DDI can't be calibrated against market or consumer evidence until E-06, E-07, and E-08 have verified sources.
3. **Prefix every `\needsource{}` with a register ID** (`E-NN` or `E-NN.n`) so that each marker traces to one register row.
4. **Label non-evidence content in the text.** Assumptions, illustrative DDI scenario values, and open questions must be visibly labelled (for example in an `ivorybox`). They must not take the form of facts that lack a citation.
5. **Treat COI material carefully.** For environmental and market claims, report who commissioned each study, and present ranges rather than single values (protocol §6.2).
6. **Disclose AI use** in a short methodology section of the report: what the assistant did, and how a human or a tool-verified session verified its outputs.
7. **Automated enforcement (needs approval).** Ask for a `qa-typeset` or `qa-infra` extension that:
   (a) fails a `FINAL=1` build if the `\needsource` count is above zero
   (b) fails if any cited key carries `note = {UNVERIFIED}`
   (c) fails if any `@online` entry lacks `urldate`
   (d) warns if any `@article` lacks a `doi`
   This changes `scripts/qa/**`, which is a protected path. It should be staged in `proposals/` and added to `docs/approval-queue.md` by the orchestrator. This member didn't make the change.

## 3. Proposed evidence acceptance criteria for the PRD

These are proposed as measurable criteria for a PRD requirement "Evidence integrity".

| ID | Criterion | Target | How it is measured |
|---|---|---|---|
| EV1 | Unresolved evidence markers | **0** `\needsource` and 0 `% TODO(source)` in V4 | Class warning count in `output/main.log`; grep of `chapters/` |
| EV2 | Traceability of quantitative figures | **100 %** of numbers in the text, tables, and graphs map to a register row with status `verified`, `assumption`, or `illustrative`, with unit, reference year, geography or segment, and method recorded | Red-team audit of every figure, cross-checked with the register |
| EV3 | Verified sources (total) | **≥ 30** distinct cited entries, all `verified` | Count of cited keys in `.bbl` against the register |
| EV4 | Peer-reviewed or institutional sources (Tiers 1–4) | **N ≥ 18** cited, of which **≥ 10** are Tier 1 (peer-reviewed) | Tier column in the register |
| EV5 | Topic coverage | Each P1 and P2 topic (E-03, E-04, E-05, E-06, E-07, E-08, E-09) has **≥ 2** Tier 1–4 sources; each P3 topic (E-01, E-02, E-10) has **≥ 1** | Register |
| EV6 | Reliance on industry and news material | Tier 5 + Tier 6 ≤ **40 %** of cited keys; Tier 6 (news) ≤ **10 %**; **0** figures supported only by Tier 5 or 6 without triangulation | Register tiers and notes |
| EV7 | Citation hygiene | **0** cited `UNVERIFIED` entries; **100 %** of `@online` entries have `urldate`; **100 %** of articles have a DOI where one exists | `references.bib` check (automated once recommendation 7 is approved) |
| EV8 | Verification audit | At each gate, the red team samples **≥ 5** verified rows (all rows if fewer); **0** mismatches between claim, source, and recorded page or section | Agent-run record in `docs/agent-runs/` |
| EV9 | Disagreement handling | Every topic where sources disagree reports a range, with a reason, and **0** single values chosen without justification | Red-team review |
| EV10 | AI transparency | A methodology section discloses AI assistance and how it was verified | Present in the report; reviewed at V4 |

### Justification for N = 18 and the total of 30

- **Bottom up:** The search plan asks for two Tier 1–4 sources for each of the seven P1 and P2 topics (14), and one for each of the three P3 topics (3), which gives 17. One more is added for the DDI method itself (a multi-criteria decision analysis reference), so **N = 18**.
- **Density:** For a report of at least 25 pages, 30 sources is roughly one cited source per substantive page, plus a margin for the economics chapter, which is figure-heavy. That's in line with what's normal for a preparatory academic report, and it can be reached in one or two focused research sessions.
- **Feasibility:** The figure is high enough to support a real critical literature review. It's not so high that it invites citation padding with weak sources, which EV6 limits as well.
- **≥ 10 Tier 1:** The technology topics (E-03, E-04) have a deep peer-reviewed literature and can supply most of these. The economics and consumer topics probably can't, which is why the remaining Tier 2–4 slots exist.

### Staged targets by version

These are proposed so that progress is measurable without pretending V1 achieved research.

| Gate | Verified sources | Tier 1–4 | `\needsource` count |
|---|---|---|---|
| V1 | 0 (research blocked; recorded honestly) | 0 | Recorded as a baseline |
| V2 | ≥ 15 | ≥ 9 | Lower than at V1; 0 in E-03, E-04, E-06, E-07 |
| V3 | ≥ 25 | ≥ 15 | ≤ 5, all with an owner in TODO.md |
| V4 | ≥ 30 | ≥ 18 | **0** |

## 4. Disagreement: integrating the literature review into the thematic chapters

The plan relayed to the committee integrates the literature review into the thematic chapters instead of having a standalone chapter. Prompt 07 lists a "Critical literature review" as a separate section (§5, item 4), but it also allows adaptation with documented justification.

**Position: I partly disagree. I recommend a hybrid.**

Integration has real benefits. It avoids a descriptive "who said what" chapter that is cut off from the analysis, it keeps evidence next to the claims it supports, and it reduces repetition. I support integrating the **topic-specific** evidence into the technology, economics, environmental, and decision chapters.

Pure integration, though, carries four risks:

1. **No critical synthesis.** If the literature is spread across chapters, nothing in the report has to assess the *body* of evidence as a whole: its quality, its funding biases, where sources disagree, and where it's missing. That assessment is the "critical" part the prompt asks for, and it's what most clearly separates this report from a descriptive summary.
2. **No reportable review method.** An academic literature review should say how sources were found and selected (databases, queries, inclusion and exclusion criteria, tiers). Without a home in the report, that method usually gets dropped.
3. **Requirement traceability.** A reviewer checking the report against prompt 07 will look for a literature review. If it's dissolved into the chapters, the deviation has to be justified explicitly in the PRD, or it reads as an omission.
4. **The DDI needs a foundation.** The decision framework's criteria and weights should be grounded in a visible evidence map: which criteria are well supported and which rest on assumptions. A standalone section can supply that map.

**Recommended hybrid:** Keep topic evidence integrated in the thematic chapters. Add a short standalone section, or a short chapter (about 2–3 pages), called something like "Evidence base and critical review". It should contain:
(a) the search and selection method, from the search plan and this protocol
(b) a summary table of evidence by topic and tier, drawn from the register
(c) the main disagreements and conflict-of-interest patterns
(d) the evidence gaps that the DDI has to handle as assumptions

It can only be written **after** the V2 research session. In V1 it should exist only as a planned heading in the PRD, not as drafted text, because there's no evidence to review yet.

If the committee keeps full integration anyway, the minimum fallback is to record the justification in `docs/decisions.md`, and to put items (a) to (d) into the introduction or a methodology section, so that the critical-review function is still met somewhere.

## 5. Items for the orchestrator

- Record the interpretation of CLAUDE.md rule 2 described in §1.4 in `docs/decisions.md`.
- Add recommendation 7 (automated evidence checks in `scripts/qa/`) to `docs/approval-queue.md` as a proposal. It's a protected path.
- Change the V1 research item in PLAN.md to "planned (research access blocked 2026-11-27)", and make the research session the first task of V2.
- Bring the EV1–EV10 criteria and the staged targets into the full PRD.
