# INC-20261129-02: Hand-typed sensitivity claim contradicted its figure

| Field | Value |
|---|---|
| Status | resolved |
| Severity | high |
| Detected by | red-team (V3 review, RT3-01) |
| Detected at | 2026-11-29 |
| Affected files | `chapters/06-ddi.tex`, `scripts/ddi/ddi_numbers.py`, `graphs/ddi-numbers.tex` |
| Related commits | introduced in the V2 DDI work; fixed in the V3 commit |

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

## Resolution
Fixed in the responsible component (reproducibility rule): `scripts/ddi/ddi_numbers.py` now emits `\ddiTornadoTop`, `\ddiTornadoSecond` and their swings; `chapters/06-ddi.tex` uses them and no longer asserts a ranking by hand. `graphs/ddi-numbers.tex` regenerated with `scripts/graphs/ddi_analysis.py`; `tests/test_ddi.py` (macro freshness) passes.

## Prevention
- [x] Generator emits rankings as well as numbers (`ddi_numbers.py`)
- [x] Rule (D86): any ordinal statement about model output (largest, first, leads) must use a generated macro
- [ ] Test added in `tests/`: covered by the existing macro-freshness test once the text uses macros

## Lessons learned
Generating numbers is not enough; the words that interpret them must come from the same computation.
