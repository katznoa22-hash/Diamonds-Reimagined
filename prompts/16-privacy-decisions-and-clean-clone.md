# Prompt 16: Privacy Decisions (A25, A16) and Clean-Clone Test (A12)

- **Date:** 2026-11-29
- **Given to:** Claude Code 2.1.332 (Claude Opus 5.5), on Avital's computer
- **Purpose:** Record the owners' decisions on Git history and email privacy; run the approved clean-clone test; no V4 work
- **Result:** A25 and A16 closed (D94, D95), INC-20261129-01 closed as accepted risk; A12 verified (D96, `docs/agent-runs/2026-11-29-clean-clone.md`); approval queue, TODO, PLAN updated

The preceding prompt (read-only pre-V4 report, no file changes) asked for the repository status, an A25 privacy analysis, A24 USGS download instructions, a prioritized V4 task list, and an inventory of outdated items. Its answer was given in the session only.

---

```text
We accept the existing Git history and the visibility of our personal email addresses and historical Windows usernames.

- Close A25 as an explicitly accepted privacy risk.
- Close A16 with the decision to retain our existing Git email configuration.
- Preserve the complete Git history and both contributors' attribution.
- Do not rewrite history, force-push, or change repository visibility.
- Update the relevant incident record, decision log, approval queue, TODO.md, and PLAN.md.
- Approve A12 for a clean-clone reproducibility test in a separate directory without modifying the original repository.

Record these decisions in the prompt documentation. Do not begin V4 implementation yet. Wait for further instructions.
```
