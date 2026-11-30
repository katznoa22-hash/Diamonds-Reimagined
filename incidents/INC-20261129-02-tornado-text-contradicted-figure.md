# INC-20261129-02: Hand-typed sensitivity claim contradicted its figure

| Field | Value |
|---|---|
| Status | resolved |
| Severity | high |
| Detected by | red-team (V3 review, RT3-01) |
| Detected at | 2026-11-29 |
| Affected files | `chapters/06-ddi.tex`, `scripts/ddi/ddi_numbers.py`, `graphs/ddi-numbers.tex` |
| Related commits | sentence introduced in `c66c76b` (2026-11-28, V2 DDI implementation); removed and replaced by generated macros in `cb435ff` (2026-11-29, V3). Evidence: `git log -S "largest effect" -- chapters/06-ddi.tex` and `git log -S "ddiTornadoTop"` (completed 2026-11-30, prompt 21) |

## Summary
Chapter 6 stated that "The $C_1$ weight has the largest effect" in the gift-buyer tornado analysis. The generated figure ranks $C_6$ first; the two swings are 0.0920 and 0.0915, both printed as 0.092. The numbers were generated, but the ranking sentence was typed by hand.

## Timeline
| Time | Event |
|---|---|
| V2 | Sentence written when the inputs gave $C_1$ the largest swing (assumed; not verified) |
| V2 (D68) | Inputs made symmetric; numbers regenerated, sentence not |
| 2026-11-29 | Red Team RT3-01 |
| 2026-11-29 | Generator emits the ranking; chapter uses the macros; `test_ddi` OK |

## Evidence
Red Team: "a ±10-point change in C6 moves the gap by 0.0920; C1 moves it by 0.0915." Regenerated macros: `\ddiTornadoTop` = `$C_{6}$`, `\ddiTornadoTopSwing` = `0.092`, `\ddiTornadoSecond` = `$C_{1}$`, `\ddiTornadoSecondSwing` = `0.092`.

## Root cause
**Verified:** a qualitative result (which criterion ranks first) was written as prose while the quantitative values were generated (D69 covered numbers, not rankings).

**Hypotheses (unverified):** the sentence was correct for the pre-D68 inputs.

### 5 whys (added 2026-11-30, prompt 21)
1. *Why did the PDF contradict Figure 6.4?* The ranking sentence was prose, while the swings it described were regenerated from the model.
2. *Why was the prose not regenerated?* Rule D69 required generated **numbers** only; ordinal words ("largest", "first") were not covered.
3. *Why did the V2 QA cycle not catch it?* The QA skills check typesetting, structure and files (`scripts/qa/qa.py`: undefined references, overfull boxes, placeholders, image provenance). None of them compares a sentence with the values a figure shows, so a semantic contradiction passes every automated gate.
4. *Why did the tests not catch it?* `tests/test_ddi.py` checks that the generated macros match a fresh computation. The sentence used no macro, so it was outside the test's reach.
5. *Why did the V2 Red Team not catch it?* Its re-attack "checked all 64 number macros against hand computation" (`docs/agent-runs/2026-11-28-v2-qa.md`, line 51). That covered numbers, not ordinal wording. The V3 review (PLAN.md, V3) was the first to compare the sentence with the plotted swings. The two swings (0.0920 and 0.0915) also round to the same printed value, so the contradiction was not visible from the printed numbers alone.

## Resolution
Fixed in the responsible component (reproducibility rule): `scripts/ddi/ddi_numbers.py` now emits `\ddiTornadoTop`, `\ddiTornadoSecond` and their swings; `chapters/06-ddi.tex` uses them and no longer asserts a ranking by hand. `graphs/ddi-numbers.tex` regenerated with `scripts/graphs/ddi_analysis.py`; `tests/test_ddi.py` (macro freshness) passes.

## Prevention
- [x] Generator emits rankings as well as numbers (`ddi_numbers.py`)
- [x] Rule (D86): any ordinal statement about model output (largest, first, leads) must use a generated macro
- [ ] Test added in `tests/`: covered by the existing macro-freshness test once the text uses macros

## Lessons learned
Generating numbers is not enough; the words that interpret them must come from the same computation.
