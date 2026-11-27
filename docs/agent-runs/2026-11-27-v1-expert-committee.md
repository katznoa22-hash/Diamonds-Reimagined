# V1 Expert Committee (prompt 07, 2026-11-27)

Real agent runs in Claude Code 2.1.332. The session's permission mode was `dontAsk`: **web search and web fetch were denied**, so no agent could verify any external source. This shaped the whole of V1 (see §4).

## 1. Members and actual deliverables
| Seat | Agent | Deliverables actually written |
|---|---|---|
| Materials science & manufacturing technology | general-purpose (role-prompted) | `chapters/02-technology.tex`; `docs/committee/materials-science.md` |
| Economics & market research (+ environment/ethics) | general-purpose (role-prompted) | `chapters/03-economics.tex`, `chapters/04-environment-ethics.tex`; `docs/committee/economics-ethics.md` |
| Decision science | general-purpose (role-prompted) | `chapters/05-alternatives.tex`, `06-ddi.tex`, `07-validation.tex`; `docs/committee/decision-science.md` |
| Academic research & citation integrity | general-purpose (role-prompted) | `docs/research/source-verification-protocol.md`, `evidence-register.md`, `search-plan.md`; `docs/committee/citation-integrity.md` |
| Editorial design & LaTeX production | general-purpose (role-prompted, read-only) | `docs/committee/editorial-design.md` |
| Quality assurance | **detector** (existing agent) + QA skills | V1 checkpoint inspection (`2026-11-27-v1-qa-checkpoint.md`) |
| Orchestrator | main session | chapters 00, 01, 08, 09; class v0.4; DDI diagram; PRD/PLAN/TODO; builds |

**Why role-prompted general-purpose agents:** new agent definitions belong in `.claude/agents/`, which is protected and cannot be written in `dontAsk`. The prompt allows new definitions "only where necessary and permitted". Role prompts achieved the same separation without a protected change.

## 2. Key recommendations (from the memos)
- **Materials science:** score physical quality only from a verified grading report, with grade tolerance bands. Origin carries no premium or penalty within physical quality. Split certification and traceability into a certification sub-score and a traceability sub-score; a laser inscription is supporting evidence only.
- **Economics:**
  - Purchase cost is the total cost at a matched specification.
  - Environmental evidence is scored for the specific stone or supplier, not the category.
  - Consumer-preference data sets default weight ranges only.
  - Resale is the expected value loss as a range, with a "never resell" option.
- **Decision science:**
  - Gates before aggregation, then target or ordinal normalization (avoids rank reversal), then a weighted sum.
  - Swing weighting is primary, with six illustrative profiles.
  - C5 is redefined as audience acceptance, and C6 as pessimistic value retention.
  - The V2 plan: 5 scenarios, break-even weights, Monte Carlo.
- **Citation integrity:** acceptance criteria EV1–EV10 (≥ 30 verified sources and ≥ 18 Tier 1–4 by V4; 0 `\needsource`), staged targets per version, a source hierarchy, and a verification procedure.
- **Editorial:** 18 measurable visual criteria. The top three:
  - add accessible text colours: antique gold `#8A6A3A` 4.71:1, deep taupe `#6E665E` 5.31:1;
  - narrow the text block to about 140 mm;
  - a shared graph style plus a `final` class option that turns pending markers into errors.

## 3. Disagreements and how they were resolved
| # | Disagreement | Raised by | Resolution |
|---|---|---|---|
| DG1 | The literature review should not be *only* integrated into chapters; add a central evidence-base or review-method section | citation integrity, materials science, economics (independently) | **Adopted:** a standalone *Evidence Base and Critical Review* section in V2, after research (D52) |
| DG2 | Ethical and social provenance needs its own criterion | economics (D2) vs decision science (folded into C3) | **Open** (PRD OQ1): kept in C3 for V1; the committee decides in V2 with face-validity input |
| DG3 | Certification and environmental evidence overlap, so evidence could be counted twice | economics (D3), materials science | Partly resolved by C4 evidence shrinkage (`eq:ddi-c4`); a boundary rule is still open (OQ3) |
| DG4 | "Consumer preferences" counts the decision-maker's taste twice (as a criterion and in the weights) | decision science | **Resolved:** C5 = audience acceptance |
| DG5 | Cost and resale must not absorb the same price trend | decision science, economics (D4) | **Resolved:** C1 point-in-time; C6 as a dimensionless retention ratio |
| DG6 | Treatment and disclosure has no home in the criteria | materials science | **Resolved:** part of C2 residual quality |
| DG7 | Business criteria (availability, lead time, supplier risk) are missing | decision science | **Open** (OQ2): candidate C7 in V2 |
| DG8 | A full ivory page background doesn't suit print; Palatino + Helvetica pairing; row shading on by default | editorial | **Deferred to V2 class work.** The `print` option already removes the page colour. |
| DG9 | The page budget is 30–36 pages, but the draft is 78 | editorial (budget) vs drafting agents (exceeded the ~3–5 page briefs) | **Adopted:** condense in V2 (D55) |

## 4. Research access limitation
- `WebSearch` was denied: `Permission to use WebSearch has been denied because Claude Code is running in don't ask mode.` `WebFetch` is an `ask` rule, so it is denied in `dontAsk` too. A web-fetch subagent was not used, because that would route around the same denial.
- **Consequences:** **0 verified sources** in V1. **117** `\needsource` markers in the draft (class log count), each recording what its source must establish. No citation, statistic, DOI, URL, or quotation was invented. The citation-integrity expert's protocol, register, and search plan let the next web-enabled session do the research directly.

## 5. Orchestrator observations about the agents' work
- The drafting agents wrote 2–4× their length briefs (technology 12 pp, economics 12 pp, DDI 16 pp). The content is substantive but redundant in places; the Detector was asked to name the redundant passages.
- Two agents flagged build risks in their own work (column specs, labels in not-yet-written chapters). The first full build succeeded once the orchestrator had fixed a class load-order defect (amsmath vs cleveref).
