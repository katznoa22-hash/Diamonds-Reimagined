# Prompt 05: Final Infrastructure Verification

- **Date:** 2026-11-27
- **Given to:** Claude Code 2.1.332 (Claude Opus 5.5), on Noa's computer, after the owner applied `proposals/phase04` and restarted the session
- **Purpose:** Verify the applied phase-04 infrastructure and confirm readiness for V1
- **Result:** See `docs/agent-runs/2026-11-27-final-infrastructure-verification.md`

> The verification results listed in the prompt were **reported by the owner** from their own terminal. They are quoted here as given. Claude's independent re-runs are recorded separately in the evidence file.

---

```text
# Prompt 05 – Final Infrastructure Verification

The human owner has successfully applied the Phase 04 proposals outside Claude Code and restarted the session.

Actual verification results:

- LuaLaTeX build: exit code 0, 8 pages.
- IEEE smoke test: exit code 0.
- Unit tests: 43 tests, 42 passed, 1 skipped.
- QA Super: exit code 0, 0 failures, 17 warnings.
- All eight QA Skills have been installed.
- Matplotlib 3.11.2, NumPy 2.5.5 and Pandas 3.1.1 have been successfully installed.
- GitHub CLI installation was previously attempted by the human owner outside Claude Code and failed with exit code 1603. GitHub CLI is optional. Do not retry its installation.

Complete the remaining infrastructure verification autonomously:

1. Inspect the applied changes and current Git status.
2. Verify that the updated permissions and QA Skills are operational.
3. Verify Python library imports and document the dependencies for Avital's workstation.
4. Run the permitted build and QA checks.
5. Verify that the Fixer can perform a build after making corrections.
6. Record the actual verification results and remaining warnings.
7. Update the approval queue, TODO, PLAN and README.
8. Save this exact prompt as prompts/05-final-infrastructure-verification.md.
9. Create a meaningful local commit using safe-commit.
10. Verify reproducibility from a separate clean local clone if permitted.
11. Confirm readiness for V1.

Execute routine operations independently. Do not request unnecessary approvals. If blocked, continue other tasks and consolidate remaining blockers into one final summary.

Preserve existing security protections. Do not delete files, force-push, rewrite history or bypass permission restrictions.

Do not create a GitHub repository yet. The owners will establish one shared repository for Noa and Avital.

Do not start V1 report writing yet.

Begin execution now.
```
