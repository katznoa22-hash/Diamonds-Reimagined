# Prompt 01: Project Initialization

- **Date:** 2026-11-26
- **Given to:** Claude Code (Claude Opus 5.5), on Noa's computer
- **Purpose:** Set up the Assignment 02 repository, environment check, LaTeX scaffold, and multi-agent infrastructure
- **Result:** See `docs/environment-check.md` and `docs/decisions.md`

---

```text
Act as the lead software architect and project manager for our academic Assignment 02.

Project information:
- Project title: Diamonds Reimagined
- Assignment: 02
- Team identifier: noavital
- Team members: Noa and Avital
- Current workstation: Noa's computer
- Report language: English only
- Design direction: Ivory Elegance
- Main focus: diamond technology, economics, and decision-making.

Execute the following initialization tasks autonomously:

1. Inspect the current project directory and verify that it is separate from Assignment 01.
2. Verify Git, GitHub authentication, Python, pip, MiKTeX, XeLaTeX, and GitHub CLI availability.
3. Verify the configured Git identity without exposing credentials or authentication tokens.
4. Initialize a new local Git repository if one does not already exist.
5. Create a professional project directory structure containing:
   - .claude/agents/
   - .claude/skills/
   - chapters/
   - figures/
   - graphs/
   - scripts/
   - data/
   - references/
   - prompts/
   - docs/
   - tests/
   - incidents/
   - output/
6. Create an initial README.md, .gitignore, and CLAUDE.md.
7. Prepare the project structure for a modular LaTeX report with a main .tex file, separate chapter files, and a custom .cls file.
8. Prepare the infrastructure for a multi-agent workflow, including Detector, Fixer, automated Red Team, and incident investigation.
9. Save this initialization prompt in prompts/01-project-initialization.md.
10. Document the environment verification results in docs/environment-check.md.

Execution rules:
- Execute routine project-local operations without unnecessary clarification questions.
- Make reasonable, reversible decisions independently and document them.
- Do not modify Assignment 01 or unrelated files.
- Do not expose secrets or credentials.
- Do not change global system settings.
- Do not create a public GitHub repository or push anything yet.
- Do not fabricate research, data, citations, agent execution results, or team contributions.
- Do not begin writing the final report yet.
- If an essential dependency is missing, document it.
- Stop only for significant security, permission, or irreversible decisions.

Perform the tasks, not merely describe them.

At completion, provide a concise summary of completed tasks, created files, verification results, remaining blockers, and recommended next steps.
```
