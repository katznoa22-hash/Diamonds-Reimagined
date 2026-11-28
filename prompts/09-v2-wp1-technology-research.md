# Prompt 09: V2 WP1, Technology and Grading Research (Chapter 2)

- **Date:** 2026-11-28
- **Given to:** Claude Code 2.1.332 (Claude Opus 5.5), on Avital's computer
- **Purpose:** V2 WP1 (Avital): resolve A20, verify sources, update Chapter 2; diagnose the guard-hook outage
- **Result:** `docs/research/verified/technology.md`, `chapters/02-technology.tex`, `references/references.bib`, `incidents/INC-20261128-02-guard-hook-unicode-crash.md`, `docs/decisions.md` (D71–D73), `docs/approval-queue.md` (A20, A22, A23)

The session received these prompts in sequence (verbatim). A preceding status-check prompt (in Hebrew, read-only) is not reproduced, as the project's documentation is English-only; it asked to verify the folder and remote, pull, and report versions, PRD, agents, and V2 progress without changing files.

---

```text
Start V2 WP1, assigned to Avital.

Follow the existing PRD, PLAN, TODO, and V2 research prompt.

Resolve the A20 WebFetch blocker using only necessary permissions. Request approval if required.

Research and update Chapter 2 using verified, credible sources. Never fabricate citations or data.

Use the detector agent for targeted QA and the fixer only if needed.

Preserve V0/V1 and do not modify Noa's work packages.

Update progress documentation and save this prompt using the existing project convention.

Do not commit or push yet.

Minimize token usage, file reads, and agent calls. Report results and blockers concisely.
```

```text
Continue WP1 from your current progress.

Diagnose and fix the blocking hook according to project rules. Use the incident-investigator and fixer agents where appropriate. Do not bypass security controls.

Apply the prepared Chapter 2 and bibliography edits. Preserve unverified source markers and document source limitations.

Save prompt 09 and the verified technology research file. Update the evidence register, TODO, PLAN, and A20 status.

Run the build and targeted detector QA.

Follow the PRD and project conventions. Preserve V0/V1 and Noa's work packages.

Do not commit or push yet. Reuse existing research, minimize token usage, and report results concisely.
```

```text
Apply the proposed minimal encoding fix to scripts/hooks/guard.py using an authorized method. Verify that only the intended exception handler changes. Preserve all security controls. If manual intervention is required, provide exact instructions and stop.
```

```text
Continue WP1 as planned. Reuse existing research, document the incident, run build and detector checks, and report briefly. Do not commit or push yet.
```

## Notes
- The incident-investigator and fixer agents were not used for the hook: the broken hook blocked every agent write as well, so the human applied the approved one-line fix manually (INC-20261128-02).
