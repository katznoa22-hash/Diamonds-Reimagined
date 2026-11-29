# INC-20261129-01: Personal identifiers in a published audit document

| Field | Value |
|---|---|
| Status | **closed: accepted risk** (owners' decision 2026-11-29, prompt 16; A25 closed, D94) |
| Severity | high |
| Detected by | red-team (V3 review, RT3-02) |
| Detected at | 2026-11-29 |
| Affected files | `docs/agent-runs/2026-11-27-publication-audit.md` (line 24) |
| Related commits | introduced by commit 2487d61 ("Add publication audit…"); pushed to the shared repository |

## Summary
A table row of the publication audit recorded the search pattern used to look for personal data. The pattern listed local usernames and email fragments that, read together, reconstruct a team member's personal email address, the very data the document says it left out. The file is in the shared GitHub repository.

## Timeline
| Time | Event |
|---|---|
| 2026-11-27 | Audit document written and committed (2487d61), later pushed |
| 2026-11-29 | V3 Red Team reports RT3-02 |
| 2026-11-29 | Orchestrator redacts the pattern in the working tree; incident opened |

## Evidence
Red Team RT3-02: "The search pattern itself contains two local usernames and an email local part, next to `@gmail\.com`. Together they rebuild the Gmail address that line 30 says was 'left out here on purpose'." The redacted row now reads "(pattern redacted 2026-11-29 …)". The original text is not reproduced here.

## Root cause
**Verified:** the audit documented its own search terms verbatim; `check_repo.py` did not flag them because the identifiers were split by regex escapes and alternation, so no single match formed an email address or home path.

### 5 whys
1. Why was the address reconstructable? The search pattern was written into the document.
2. Why was the pattern written? The audit recorded commands verbatim for reproducibility.
3. Why wasn't it blocked? The content rules match whole addresses and ASCII home paths only (see also RT3-03).
4. Why wasn't it caught in review? Earlier reviews looked for whole identifiers, not fragments.

## Resolution
- The pattern is redacted in the working tree (V3 commit).
- **Not done:** removing it from Git history would require rewriting published history, which the project rules forbid without an owner decision. Queued as **A25** for the affected owners.
- **Owners' decision (2026-11-29, prompt 16):** "We accept the existing Git history and the visibility of our personal email addresses and historical Windows usernames." The history is kept complete with both contributors' attribution; no rewrite, no force-push, no visibility change. The pattern stays in snapshots `2487d61` to `ea10773` of the audit document; it is absent from the current tree since `cb435ff`. The related commit-metadata exposure (personal email addresses on all commits) is accepted under A16 (D95).

## Prevention
- [ ] Test added in `tests/`: not applicable (fragments cannot be matched reliably); the related home-path gap is staged in `proposals/v3/check_repo-home-path.md` (A27)
- [x] Rule: documented here and in `docs/decisions.md`: audit records describe search terms by category, never by value
- [ ] Agent prompt updated: not needed

## Lessons learned
Reproducibility of a privacy search must not reproduce the private data it searches for.
