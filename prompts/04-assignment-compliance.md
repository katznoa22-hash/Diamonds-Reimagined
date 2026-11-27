# Prompt 04: Assignment Compliance and Infrastructure Readiness

- **Date:** 2026-11-27
- **Given to:** Claude Code 2.1.332 (Claude Opus 5.5), on Noa's computer
- **Session permission mode:** `dontAsk` (operations that weren't pre-approved were denied automatically)
- **Purpose:** Align the infrastructure with the lecturer's official requirements before V1
- **Result:** See `docs/phase04-compliance.md`, `proposals/phase04/`, `docs/approval-queue.md`, `docs/agent-runs/`

---

```text
# Prompt 04 – Assignment Compliance and Infrastructure Readiness

Continue the existing Diamonds Reimagined project for Assignment 02, group noavital, developed jointly by Noa and Avital.

The official lecturer requirements have now been reviewed. Update the existing infrastructure to comply with the following requirements before starting academic report production.

## Official requirements

- English-language final report: minimum 25 pages.
- Mandatory LuaLaTeX compilation using MiKTeX.
- Custom reusable CLS template.
- Modular LaTeX project with main.tex and separate chapter files.
- IEEE bibliography style.
- Professional banner, footer, tables, figures and original Python-generated graphs.
- Required project documentation: PRD.md, PLAN.md, TODO.md and root README.md.
- Actual multi-agent collaboration.
- Separate Detector and Fixer agents.
- Automated Red Team review.
- Incident investigations.
- Saved numbered prompts and actual Skill files.
- Reproducible compilation from the complete source files.

## Tasks

1. Inspect and preserve all existing project infrastructure and Git history.

2. Replace the current XeLaTeX build workflow with LuaLaTeX and Biber. Verify the installed compiler and adapt the existing CLS without losing the Ivory Elegance design.

3. Configure IEEE bibliography formatting.

4. Create or update PRD.md, PLAN.md and TODO.md as preliminary planning documents. The full expert committee PRD will be developed during V1.

5. Create or adapt the following QA Skills using valid Claude Code Skill definitions:

   - qa-super
   - qa-bidi
   - qa-table
   - qa-code
   - qa-img
   - qa-typeset
   - qa-infra
   - qa-cls-version

   Preserve the lecturer's original skill names in the documentation.

6. Verify that the existing Detector, Fixer, Red Team and Incident Investigator agents are functional.

7. Perform a real multi-agent communication and delegation test. Prefer supported Agent Teams with direct communication. If unavailable, test supported alternatives and clearly document the limitations. Do not confuse agent definition files with actual agent execution.

8. Establish the mandatory reproducibility rule: defects must be addressed through improvements to the responsible Skill or CLS, followed by regeneration and regression testing. Do not hide defects through isolated manual text patches.

9. Compile the existing placeholder report using LuaLaTeX. Verify the actual PDF, build logs and reproducibility.

10. Document a four-version roadmap:

    - V1: Expert committee, PRD, research and first draft.
    - V2: Content, original decision model, economic analysis and visual enhancement.
    - V3: Red Team, incident investigations and corrections.
    - V4: Final professional report and submission.

11. Record the existing GitHub CLI installation failure accurately. Do not retry unnecessary installations.

12. Verify local Git status, existing checkpoints, approved remote configuration and safe Git scripts.

13. Save this exact prompt as prompts/04-assignment-compliance.md.

14. Update README.md and create a meaningful local Git commit.

## Autonomous execution

Execute all permitted routine operations independently.

Do not ask for continuous approvals or unnecessary clarifications.

If an operation is blocked by permissions, continue other independent tasks and include the blocked operation in the final summary.

Preserve existing security protections.

Do not delete project files, rewrite Git history, force-push, create unauthorized repositories, or modify Assignment 01.

Push only to an explicitly approved remote if one exists.

Do not fabricate agent activity, test results, commits or evidence.

## Completion

Provide one consolidated summary including:

- Completed tasks.
- Actual LuaLaTeX compilation results.
- IEEE bibliography configuration.
- QA Skills created and tested.
- Agents actually executed.
- Multi-agent communication test results.
- Git status.
- Remaining blockers.
- Human actions required, if any.

Do not start V1 research or academic report writing yet.

Begin execution now.
```
