# Prompt 06: Shared GitHub Repository Setup

- **Date:** 2026-11-27
- **Given to:** Claude Code 2.1.332 (Claude Opus 5.5), on Noa's computer
- **Purpose:** Pre-publication audit, connect the shared public repository, document collaboration, and push
- **Result:** See `docs/agent-runs/2026-11-27-publication-audit.md` and `docs/collaboration.md`

---

```text
# Prompt 06 – Shared GitHub Repository Setup

The project owner has successfully created the official public GitHub repository for Assignment 02, group noavital.

Approved remote URL:
https://github.com/katznoa22-hash/Diamonds-Reimagined.git

This is the single shared repository for Noa and Avital.

The owner explicitly authorizes connecting this repository and performing a normal, non-destructive push after successful verification.

Tasks:

1. Inspect the current Git status, branch, commit history and remote configuration.
2. Perform a pre-publication security and privacy audit of all tracked files and Git history. Check for credentials, API keys, tokens, sensitive personal information, local machine paths and private configuration.
3. Verify that .gitignore excludes sensitive and unnecessary generated files while allowing the required report PDF and project sources.
4. Verify the existing safe-push script and approved-remote configuration requirements.
5. Configure the approved remote using the existing security workflow, if permitted.
6. Update README.md with the official repository URL, group code and shared collaboration workflow.
7. Document how Avital should clone the repository and continue development from her own workstation and GitHub account.
8. Save this exact prompt as prompts/06-shared-github-setup.md.
9. Commit the appropriate changes using safe-commit.
10. Push to the approved remote using safe-push only if the privacy audit passes and all required permissions are available.
11. Verify the remote branch and uploaded files.

Do not fabricate contributions from Avital.

Do not force-push, delete files, rewrite Git history, expose credentials or bypass security restrictions.

If any operation requires human approval or is blocked, continue independent tasks and provide the exact remaining commands in one consolidated summary.

Do not install GitHub CLI. Use the existing Git installation.

Do not start V1 yet.

Begin execution now.
```
