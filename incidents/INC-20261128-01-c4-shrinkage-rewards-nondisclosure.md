# INC-20261128-01: C4 evidence shrinkage rewards non-disclosure when the footprint score is below the default

| Field | Value |
|---|---|
| Status | **resolved, 2026-11-28** (see the Resolution update). Originally: investigating; at the time of the investigation `scripts/ddi/ddi_model.py` line 56 still held the original formula. |
| Severity | high (method defect that contradicts two stated properties of the DDI; no published number affected, see Impact) |
| Detected by | red-team (V2 Red Team, finding RT-07, as reported by the orchestrator) |
| Detected at | 2026-11-28; the V2 Red Team's tool calls in `output/guard-audit.log` span 18:14:45 to 18:19:30 (+0200 assumed, as in INC-20261127-02). Exact time of the finding: unknown |
| Affected files | `chapters/06-ddi.tex` (`eq:ddi-c4`, lines 57-62); `scripts/ddi/ddi_model.py` (`c4_score`, lines 51-56); `docs/committee/decision-science.md` (D5, line 30); claims that the defect contradicts: `chapters/06-ddi.tex` line 62, `chapters/04-environment-ethics.tex` lines 186 and 191-192, `chapters/07-validation.tex` line 21; staged test `proposals/v2/tests/test_ddi.py` (`test_c4_shrinkage`, lines 30-33) |
| Related commits | `ee1b7f3` "V1: expert committee PRD and first academic draft" (session-start snapshot). That it contains `eq:ddi-c4` is **unverified**, because `git log`/`git show` were denied to this investigator. `scripts/ddi/ddi_model.py` has status `A` (staged, never committed) in the session-start snapshot, so the code defect has not been committed. Whether anything was pushed: unknown. |

## Investigation constraints
The guard hook denied this investigator's shell (three read-only `git log` attempts, `output/guard-audit.log` lines 629-631: `[guard] incident-investigator may run only the build (without -Clean), the unittest suite, the integrity check, or read-only git commands.`). The denial was recorded and not worked around. All evidence below comes from Read/Grep/Glob, the session-start `git status` snapshot, and the facts given by the orchestrator. The model was **not executed** by the investigator. The numeric impact check below is hand arithmetic on the JSON inputs.

## Summary
`eq:ddi-c4` interpolates between the claimed footprint score ṽ and a default v° with weight e/3. When ṽ < v°, more evidence moves the score down toward ṽ, so a poor environmental performer scores best by disclosing nothing (ṽ = 0, v° = 0.3: e = 0 gives 0.3, e = 3 gives 0.0). This contradicts the report's own claims (ch. 6, 4, 7). It went undetected through the V1 committee, the V1 Detector checkpoint and re-verification, and the V2 implementation, because no step tested the formula's properties and the illustrative inputs never had ṽ < v°. No reported number is affected.

## Timeline
| Time (local) | Event | Source |
|---|---|---|
| 2026-11-27 13:58:19-13:58:49 | A `general-purpose` agent (the role-prompted decision-science committee member) writes and edits `chapters/06-ddi.tex`. | `output/guard-audit.log` lines 352-364; committee run doc line 10 |
| 2026-11-27 13:59:53 | Same agent writes `docs/committee/decision-science.md` (disagreement D5: shrinkage toward a conservative default). | `output/guard-audit.log` line 373 |
| 2026-11-27 14:03:32-14:15:36 | V1 QA checkpoint: the Detector builds and tests, the Fixer edits `06-ddi.tex` (findings M2/M4 wording), and the Detector re-verifies. No finding concerns `eq:ddi-c4`'s behaviour. | `output/guard-audit.log` lines 394-457; `docs/agent-runs/2026-11-27-v1-qa-checkpoint.md` §2 |
| 2026-11-27 13:00-19:59 | No `red-team` entries in the guard log, so no Red Team run on the V1 method draft. | Grep of `output/guard-audit.log` (0 matches) |
| 2026-11-27 (time unknown) | V1 commit `ee1b7f3`. | session-start snapshot |
| 2026-11-28 18:02:53 | Orchestrator (`main`) writes `scripts/ddi/ddi_model.py`, implementing `eq:ddi-c4` as specified. Edited again at 18:06:17. | `output/guard-audit.log` lines 516, 542 |
| 2026-11-28 18:04:02 / 18:04:25 | Orchestrator attempts `tests/test_ddi.py` (approval queue says the write was denied in `dontAsk`; the file is absent from `tests/`), then stages it as `proposals/v2/tests/test_ddi.py`. | guard log lines 523-524; `docs/approval-queue.md` A21; Glob of `tests/test_*.py` |
| 2026-11-28 18:12:43-18:14:14 | Orchestrator runs all QA skills and `qa super`; unittest suite run at 18:12:54. | guard log lines 587-597 |
| 2026-11-28 18:14:45 | Red Team tries `py -B scripts/ddi/ddi_model.py`: **denied** by the guard. | guard log lines 603-604 |
| 2026-11-28 18:14:45-18:19:30 | V2 Red Team run; RT-07 (high) reported to the orchestrator (exact time unknown). | guard log lines 603-627; orchestrator brief |
| 2026-11-28 18:22:07 onward | This investigation. | guard log line 629 |

## Evidence
`chapters/06-ddi.tex` lines 57-62:
> shrunk toward a conservative default $v_4^{\circ}$ as the evidence weakens:
> `v_4(a) = \frac{e(a)}{3}\, \tilde{v}_4(a) + \left(1 - \frac{e(a)}{3}\right) v_4^{\circ}.`
> An unverifiable claim of low impact therefore cannot score as well as a verified one.

`scripts/ddi/ddi_model.py` lines 51-56:
```python
def c4_score(footprint_score, evidence_grade, default_score):
    """eq:ddi-c4: v4 = (e/3) * v_tilde + (1 - e/3) * v_default, with e in {0,1,2,3}."""
    ...
    s = evidence_grade / 3
    return s * footprint_score + (1 - s) * default_score
```

`docs/committee/decision-science.md` line 30 (D5):
> Scoring only impact rewards unverified claims, and scoring only evidence ignores performance. | C4 = performance as evidenced: the footprint score is shrunk toward a conservative default in proportion to the weakness of the evidence

Contradicted claims:
- `chapters/07-validation.tex` line 21: "**Monotonicity and dominance:** improving an input never lowers the DDI". Line 17 states these checks are "to be covered by automated tests", so the chapter does **not** claim they passed.
- `chapters/04-environment-ethics.tex` lines 191-192: "The design rewards verifiable disclosure on both sides of the market".

Counterexample (from RT-07, hand-checked against the formula): ṽ = 0, v° = 0.3 gives e = 0: 0.3; e = 1: 0.2; e = 2: 0.1; e = 3: 0.0. The derivative with respect to e is (ṽ − v°)/3, which is negative whenever ṽ < v°. The formula is monotone in ṽ (coefficient e/3 ≥ 0), so the defect is confined to monotonicity in e.

Staged test `proposals/v2/tests/test_ddi.py` lines 30-33 covers only ṽ = 0.9 > v° = 0.3:
```python
self.assertAlmostEqual(m.c4_score(0.9, 3, 0.3), 0.9)
self.assertAlmostEqual(m.c4_score(0.9, 0, 0.3), 0.3)
self.assertAlmostEqual(m.c4_score(0.9, 1, 0.3), 0.5)
```
None of the installed suites (`tests/test_structure.py`, `test_guard.py`, `test_qa.py`) mentions the DDI (Grep for `ddi`: 0 matches). `scripts/qa/qa.py` (8 skills, `REQUIRED_SKILLS` line 21) has no reference to `ddi` or monotonicity (Grep: 0 matches). The Red Team prompt (`.claude/agents/red-team.md` line 21) covers "Decision-making logic" in general terms but says nothing about testing formulas against their stated properties.

### Impact check (verified against `data/scenarios/ddi_illustrative.json`)
`anchors.C4.default_score` = 0.3. Baseline `C4_footprint_score`: a1 0.4, a2 0.4, a3 0.6, a4 0.6, all ≥ 0.3. No scenario S1-S4 overrides any C4 input (lines 26-34), and no other script varies C4 inputs (Grep of `scripts/`: only `ddi_model.py` line 179 reads them). For ṽ ≥ v°, min(ṽ, v°) = v°, so the proposed fix gives identical values (by hand: a1 0.333, a2 0.367, a3/a4 0.400). **No reported number is affected.** This was not confirmed by running the model.

## Root cause
**Verified:** `eq:ddi-c4` blends the claim and the default linearly. That gives the intended penalty only when the claim is better than the default (ṽ > v°). The design rationale (D5; ch. 6 line 62) addresses only "an unverifiable claim of low impact". No process step had to test the formula against the properties the report claims for it, and the only inputs it ever ran on (illustrative data, staged unit test) had ṽ ≥ v°.

**Hypotheses (unverified):**
- H-a: The case ṽ < v° was not considered at design time. This is inferred from the absence of any mention in D5 or ch. 6, not from a record of the committee's reasoning.
- H-b: The label "conservative default" assumes v° is at or below any plausible ṽ. With v° = 0.3 on a [0,1] scale that does not hold, and the D5 open item (decision-science.md line 49) left v° for another expert to propose. A truly pessimistic default (v° ≤ the lowest plausible ṽ) would also make the original formula monotone in e.
- H-c: How the V2 Red Team found RT-07 is unknown. Its attempt to execute the model was denied (guard log line 603), so it was probably found by reading. The full RT-07 text is not in the repository.

### 5 whys
1. **Why can a poor performer score higher by disclosing nothing?** Because v4 = (e/3)ṽ + (1 − e/3)v° moves toward ṽ as e rises, and for ṽ < v° that is downward.
2. **Why was the formula written that way?** D5 aimed to stop *unverified low-impact claims* (high ṽ) from scoring well. The shrinkage was designed and justified for that direction only (D5; ch. 6 line 62).
3. **Why did V1 review not catch it?** The V1 checkpoint was Detector → Fixer → Detector. Its findings (B1-M8) cover figures, sourcing, wording, consistency and typesetting, and none tests model behaviour. No Red Team ran on the V1 method draft (0 red-team log entries on 2026-11-27 13:00-19:59). None of the 8 QA skills inspects model properties.
4. **Why did the V2 implementation not catch it?** `c4_score` implements the equation faithfully, so a test of code against equation cannot expose a defect in the equation itself. The staged C4 test checks only the design case ṽ > v°, and no DDI test is installed (A21 pending). The illustrative inputs also never had ṽ < v°, so all outputs looked plausible.
5. **Why was there no requirement to test the properties?** No rule or version gate requires that a property claimed in prose (monotonicity in ch. 7, "cannot score as well" in ch. 6, "rewards verifiable disclosure" in ch. 4) be backed by an executable property test, or by a derivation covering every input region, before the gate passes. `qa-super` reports 0 FAIL without any model check, and ch. 7 lists the monotonicity test as future work.

## Resolution
**Update by the orchestrator, 2026-11-28 (verified by rebuild and Red Team re-attack):**
- `c4_score` = (e/3)·ṽ + (1 − e/3)·min(ṽ, v°) (Fixer), **and** v° = 0 as a pessimistic floor (decision D67, adopting this investigation's open design question). `score_alternatives` now **rejects** any v° above the lowest footprint score in the input set, so the floor is enforced in code, not only in data.
- Chapter 6 `eq:ddi-c4` and its text were updated. The claim was narrowed to "for the same claimed footprint" after the Red Team showed that a strongly favourable unverified claim can still outscore a modest verified one across two stones (a V3 option: cap unverified claims).
- **Impact correction:** the formula defect itself didn't change any number published before the fix (ṽ ≥ v° throughout, as analysed below). **But the resolution did change the published results:** with v° = 0, every C4 score changed (v4 = e/3 · ṽ), and the same fix cycle also redesigned the illustrative inputs (D68: equal footprints, a5, S5/S6). The DDI headline therefore moved from "a2 leads 5 of 6 profiles" to a 3–3 split. All current numbers come from `graphs/ddi-numbers.tex`.
- Tests: monotonicity in e is covered in `proposals/v2/tests/test_ddi.py` (not installed, A21). A two-stone comparison test is still missing (Red Team re-attack).

Original text from the investigation: in progress, not verified by this investigation. The orchestrator reports that the Fixer is changing the shrinkage target to min(ṽ, v°), i.e. v4 = (e/3)ṽ + (1 − e/3)·min(ṽ, v°), and adding a monotonicity-in-e test. Investigator notes for the fix's review (analysis, not applied):
- The fixed form is non-decreasing in e (constant when ṽ < v°) and in ṽ, and it equals the current values for all published inputs.
- **Open design question for human review:** with the fix, the e = 0 score for ṽ < v° equals ṽ, i.e. it depends on a footprint that, at grade "none", was by definition not disclosed. If an undisclosed footprint is entered as ṽ := v°, a silent poor performer still scores v° = 0.3 against 0.0 for disclosing honestly, and the incentive problem in ch. 4 lines 191-192 remains. The fix closes the monotonicity-in-e defect for a fixed ṽ, but whether it closes the non-disclosure incentive depends on how non-disclosure is encoded. An alternative is H-b (a pessimistic v°). The chapter text, D5, and the formula in `docs/committee/decision-science.md` should be updated to match whichever option is chosen.
- Per the reproducibility rule, the fix belongs in `chapters/06-ddi.tex` (the equation) and `scripts/ddi/ddi_model.py`, followed by regenerating `graphs/ddi-*.pdf` and the build.

## Prevention
Proposed only; none applied. `tests/**`, `scripts/qa/**`, `.claude/**` and `CLAUDE.md` are protected and need approval.
- [ ] **Test added in `tests/`:** a property-based test for **every** DDI criterion function and for `ddi()`. Over a grid (for example ṽ, v° ∈ {0, 0.1, …, 1}, e ∈ {0..3}, plus each criterion's anchors), assert: range [0,1]; non-decreasing in each benefit input and in e; `c4_score(ṽ, e<3, v°) ≤ c4_score(ṽ, 3, v°)`; and dominance (a dominated alternative never ranks above its dominator). The test should include at least one case per input region (ṽ < v°, ṽ = v°, ṽ > v°). Also extend `test_c4_shrinkage` in `proposals/v2/tests/test_ddi.py` with a ṽ < v° case, and install the suite (A21). This would have caught RT-07 with the given counterexample.
- [ ] **Rule added to `CLAUDE.md`:** "Every property a chapter claims for a method formula (monotonicity, bounds, 'cannot score as well', incentive claims) must be backed by a property test in `tests/` before the version gate. Equations are reviewed for every input region, not only the motivating case."
- [ ] **Agent prompt updated:** (a) `.claude/agents/red-team.md`, attack surface 3: "For every equation in the method chapters, construct edge cases, including inputs below and above every default or anchor, and check them against each property the text claims." (b) Add a Red Team review of method formulas to the V1 (and every later) version gate in `PLAN.md`, because no Red Team ran on the V1 method draft. (c) Detector: flag prose property claims that have no matching test.
- [ ] **QA proposal RT-19** (named by the orchestrator; **not found in the repository**, so its content is unverified): a QA traceability check that every `eq:ddi-*` label implemented in `scripts/ddi/ddi_model.py` is referenced by at least one test in `tests/`, reported as FAIL in `qa-super`.
- [ ] **Allow the Red Team to execute the model read-only** (for example `py -B scripts/ddi/ddi_model.py`, denied at guard log line 603). This needs approval and would be a guard change under `scripts/hooks/**`.
- [ ] **Record the V2 Red Team run** (including the full RT-07 text) in `docs/agent-runs/`. Its findings are currently cited only indirectly (RT-06 in `2026-11-28-v2-research.md`).
- [ ] **ID hygiene:** `RT-07` is also used for a different finding in `docs/agent-runs/2026-11-27-multi-agent-delegation.md` line 57 (qa-cls-version). Proposal: prefix Red Team IDs per run (for example `V2-RT-07`).

## Lessons learned
- A faithful implementation test cannot find a defect in the specification. Properties claimed in prose need their own tests, written against the claim and not the formula.
- Illustrative inputs that all fall in the design case hide behaviour in other input regions. Property tests should sweep regions deliberately.
- A defect that is "latent" in the published numbers still breaks the method's stated guarantees, and a user with different inputs would hit it.
- Calling a default "conservative" is a claim in itself and should be checked against the range of inputs it is compared with.
