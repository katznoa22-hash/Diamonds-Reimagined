# V1 QA Checkpoint: Detector → Fixer → Detector (2026-11-27)

These are real runs. The Fixer still can't build (A15), so the **orchestrator regenerated** the figure and the PDF after every Fixer change, as the prompt requires. Results are as reported by the agents and the build.

## 1. Gates before and after
| Measure | First checkpoint | After the Fixer cycle |
|---|---|---|
| `qa-super` | 8 FAIL (untracked build inputs) → 0 FAIL once staged | **0 FAIL**, 16 WARN |
| Overfull / underfull boxes | 4 / 5 | **1 / 0** |
| `\needsource` markers (class log) | 117 | **132**. The rise is honest: 15 unmarked claims are now marked. |
| Tests | 43 OK (1 skipped) | 43 OK (1 skipped) |
| Pages | 78–79 | 77 |

## 2. Detector findings and outcomes
| ID | Finding | Responsible component | Outcome (Detector re-verification) |
|---|---|---|---|
| B1 | DDI figure broken: overflowing text, arrows to nowhere, 3 alternatives instead of 4 | generator `ddi_structure.py` | **Fixed** (one label touches its box edge: cosmetic, V2) |
| B2 | 16 empirical claims without a source marker or stated as fact | chapters 01, 03, 04, 05, 08 | **Fixed**; no new unmarked claims. 3 older leftovers found (ch3:159-160, ch3:324, ch4:156-158), recorded for V2 |
| M1 | Text claimed every marker is in the evidence register | ch1, ch8 | **Fixed** (accurate wording) |
| M2 | The AI committee was presented as if human; no human review yet | ch0, 1, 4, 6, 7 | **Fixed** ("AI expert committee"; a human face-validity review is planned) |
| M3 | Report cited untracked docs | orchestrator (Git) | **Fixed by the V1 commit** |
| M4 | C3/C4/C5/C6 definitions inconsistent across chapters | ch3, 4, 8 aligned to ch6 | **Fixed** (residue: the ch6:60 "self-declared" wording vs the ch4 mapping) |
| M5 | Category vs specific-stone scope contradiction | ch5, 8, 9 | **Fixed** |
| M6 | 4 overfull lines | class `\needsource`, `\filepath` | **Partially:** the 3 `\needsource` lines fixed; the `\filepath` line is still overfull and **worse (7.5 → 14.0 pt), visible** |
| M7 | Draft twice the page budget; 7 duplicate disclaimers | chapters | Disclaimers 7 → 2; condensing is V2 (WP6) |
| M8 | Justified narrow table columns (underfull, word gaps) | class `L{}` column + 2 tables | **Fixed** |
| minor | missing full stop; "correlation check"; merged archetypes | ch2, 8, 9 | **Fixed** |

## 3. Orchestrator actions and a self-inflicted regression
- **Class:** fixed the load order (amsmath before cleveref, which was a real build failure), added `\emergencystretch`, and tried a stretchable `\Urlmuskip`. The Urlmuskip **made visible gaps inside paths** and didn't remove the overfull line, so it was **reverted** (recorded in `docs/cls-changelog.md`).
- **Graph style:** the arrow glyph U+2192 was missing in matplotlib's fallback font (Palatino Linotype; it can't see MiKTeX's TeX Gyre fonts). Fixed in `ivory_style.py` by using STIX mathtext, not by editing the figure output.

## 4. Open items carried to V2
1. The `\filepath` overfull line, ch1:65-66 (class, WP5). Fix it in the class, not by rewording.
2. **Rename C5 to "Audience acceptance"** before any elicitation material is built (Detector: becomes major otherwise). It touches the abstract, ch1, ch3, ch6, ch8, and `ddi_structure.py`.
3. ch6:60 C4 grade wording vs the ch4 mapping; 3 unmarked older claims; H2/H6 never referenced; the a1 figure label touching its border; float placement in ch6 (Table 6.1 alone on a float page).
4. QA-skill gaps (A18): qa-img doesn't check rendering; qa-typeset doesn't count underfull boxes.
