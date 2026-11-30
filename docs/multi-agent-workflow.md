# Multi-Agent Workflow

> Status (2026-11-30): the agents have been used in every version. The first runs were permission probes (`docs/agent-runs/2026-11-26-permission-probes.md`). After that came real Detector → Fixer → Detector chains, Red Team reviews at V1–V4 and incident investigations; every run is recorded in `docs/agent-runs/` and `incidents/`.
>
> Roles are enforced by the guard hook (`scripts/hooks/guard.py`), not only by the agents' prompts. See `docs/automation-permissions.md` §5.

## Agents (`.claude/agents/`)

| Agent | Role | Writes files? |
|---|---|---|
| `detector` | Finds build errors, warnings, unsourced claims, convention violations, and placeholders | No |
| `fixer` | Applies minimal fixes for a given list of findings, then rebuilds and tests | Yes (repo only; no git state changes) |
| `red-team` | Adversarial review of credibility, integrity, decision logic, and secrets | No |
| `incident-investigator` | Root-cause analysis and incident reports | `incidents/` only (enforced) |

### The `web-fetch` agent (not a project agent)
`web-fetch` is an agent type that was available in the Claude Code sessions. It is **not** defined in `.claude/agents/`, so its definition and permissions are not under this project's control. The description below is what was observed in the sessions.
- **Role:** the main session gives it one or more URLs and a question. It reads the pages and returns a written report, and it can also save a binary file such as a PDF for the main session to open.
- **Use in this project:** reading candidate sources and image licence pages during research (V2–V4). Examples: `docs/agent-runs/2026-11-29-v3-red-team.md`, `2026-11-29-v4-final.md`, `figures/SOURCE.md`.
- **Treatment of its output:** its report is model output about an untrusted web page, not evidence in itself. A source counts as verified only when the verbatim quote and metadata are recorded in `docs/research/verified/*.md`, following `docs/research/source-verification-protocol.md`.
- **Permissions:** no repository file was written by it in any recorded run. Each fetch needs approval, or is denied in `dontAsk` mode (A20).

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
