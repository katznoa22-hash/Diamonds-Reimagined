# Multi-Agent Workflow

> Status: the agents have been run **only for permission verification** (see `docs/agent-runs/2026-11-26-permission-probes.md`), not yet for reviewing content. Real review results will be recorded in `docs/agent-runs/` and `incidents/` as they happen.
>
> Roles are enforced by the guard hook (`scripts/hooks/guard.py`), not only by the agents' prompts. See `docs/automation-permissions.md` §5.

## Agents (`.claude/agents/`)

| Agent | Role | Writes files? |
|---|---|---|
| `detector` | Finds build errors, warnings, unsourced claims, convention violations, and placeholders | No |
| `fixer` | Applies minimal fixes for a given list of findings, then rebuilds and tests | Yes (repo only; no git state changes) |
| `red-team` | Adversarial review of credibility, integrity, decision logic, and secrets | No |
| `incident-investigator` | Root-cause analysis and incident reports | `incidents/` only (enforced) |

## Loop

```
 change ──► detector ──► findings? ──no──► red-team ──► verdict ready? ──yes──► human review ──► commit
               ▲             │yes                          │no
               │             ▼                             ▼
               └──────── fixer ◄─────────────────── findings list
                             │
                 regression / unresolved / critical
                             ▼
                  incident-investigator ──► incidents/INC-*.md
```

1. **Detect.** After each meaningful change, run `detector`.
2. **Fix.** Pass its findings to `fixer`. Then re-run `detector` to confirm the fixes.
3. **Red team.** At milestones (each chapter finished, and before any push), run `red-team`.
4. **Escalate.** Open an incident (via the `log-incident` skill, then `incident-investigator`) when:
   - the build or tests regress
   - the fixer fails to resolve a finding, or causes a new one
   - the red team reports a `critical` finding
   - a fabrication, secret leak, or out-of-scope edit is suspected
5. **Commit.** The main session (orchestrator) commits through `scripts/safe-commit.ps1` after the detector passes. Agents never commit or push; for the fixer, the guard enforces this. Noa and Avital review the history and agent evidence at milestones.

## Recording runs
For each real run, save a short log in `docs/agent-runs/YYYYMMDD-agent.md` with the prompt given, the agent's raw findings, and what was done about them. Never write a run log for a run that didn't happen.

## Iteration cap
If the detector→fixer loop hasn't converged after 3 rounds for the same finding, stop and open an incident instead of looping.
