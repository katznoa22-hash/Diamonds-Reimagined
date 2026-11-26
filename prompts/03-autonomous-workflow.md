# Prompt 03: Autonomous Workflow and GitHub Integration

- **Date:** 2026-11-26
- **Given to:** Claude Code 2.1.332 (Claude Opus 5.5), on Noa's computer
- **Purpose:** Unattended routine automation, safe local Git workflow, push safeguards, and the initial Git checkpoint
- **Result:** See `docs/automation-permissions.md`, `docs/decisions.md`, `docs/approval-queue.md`, and `docs/agent-runs/`

---

```text
# Assignment 02 – Diamonds Reimagined
## Phase 03: Autonomous Workflow and GitHub Integration

Project: Diamonds Reimagined
Team identifier: noavital
Team members: Noa and Avital
Current workstation: Noa's computer
Report language: English only
Design direction: Ivory Elegance

Act as the autonomous lead architect and project manager.

The project owner wants to provide instructions and allow you to execute routine project tasks independently, without requiring continuous human supervision or repeated approval requests.

### 1. Autonomous execution

Review the existing project permissions, guard hooks, agent configurations, and documentation.

Configure supported project-specific permissions to automatically allow routine operations, including:

- Creating project files and directories.
- Reading and editing project files.
- Writing LaTeX and Python code.
- Generating original figures and graphs.
- Compiling PDF documents.
- Running tests and quality checks.
- Executing project agents and skills.
- Detecting and fixing errors.
- Performing incident investigations.
- Updating project documentation.
- Saving prompts and execution evidence.
- Performing routine Git operations.

Use narrowly scoped permissions and verified project scripts rather than unrestricted shell access.

### 2. Git and GitHub automation

Configure the workflow to support automatic:

- Git status and diff.
- Git fetch.
- Git staging.
- Local Git commits.
- Non-destructive Git pulls.
- Regular Git pushes to the explicitly approved Assignment 02 repository.

Before every push:

- Verify that the remote destination is the approved Diamonds Reimagined repository.
- Check for credentials, secrets, and unintended personal files.
- Run relevant quality checks.
- Verify that existing team contributions are preserved.
- Use descriptive and meaningful commit messages.
- Preserve the actual Git identity of the current contributor.

Do not fabricate contributions from Noa or Avital.

If a merge conflict occurs, preserve both contributors' work and defer unresolved conflicts for human review.

Until the official remote repository has been created and approved, continue working locally.

### 3. Safety restrictions

Preserve and improve the existing safety mechanisms.

Block or require explicit approval for:

- Destructive file deletion.
- Recursive deletion.
- Force push, including force-with-lease.
- Git reset --hard.
- Git clean.
- Branch deletion.
- Destructive overwrites.
- Remote history rewriting.
- Access to unrelated personal files.
- Changes to Assignment 01.
- Global system configuration changes.
- Software installation.
- Repository visibility changes.
- Collaborator permission changes.
- Uploads to unapproved external destinations.

Do not enable dangerously-skip-permissions.

Do not weaken existing security protections simply to avoid approval requests.

### 4. Unattended workflow

For routine operations, proceed autonomously without asking unnecessary questions.

Use supported non-interactive permission behavior where available and compatible with the existing safety restrictions.

If an operation requires approval and is not essential:

- Skip or defer it.
- Continue other independent tasks.
- Record the blocked operation.
- Consolidate outstanding approval requests into one final summary.

Do not repeatedly interrupt the project owner for minor decisions.

Make reasonable, reversible technical decisions independently and document them.

### 5. Multi-agent quality assurance

Preserve the existing multi-agent architecture, including:

- Detector.
- Fixer.
- Automated Red Team.
- Incident Investigator.

Verify that Detector and Red Team cannot modify project source files through their permitted tools.

Preserve separation of responsibilities between detection, correction, independent review, and incident investigation.

Run actual verification tests and preserve genuine execution evidence.

Do not fabricate agent activity or test results.

### 6. Academic documentation

Maintain complete and accurate documentation of the project development process.

- Save this exact prompt in prompts/03-autonomous-workflow.md.
- Update CLAUDE.md with the autonomous execution policy.
- Update docs/automation-permissions.md.
- Update docs/decisions.md.
- Document permission changes and their limitations.
- Preserve previous prompts and documentation.
- Verify that previous prompts were saved accurately.
- Preserve genuine evidence of agent execution, detected problems, fixes, and incident investigations.
- Maintain traceability between project requirements, implementation, and verification.

### 7. Initial Git checkpoint

Review the existing project files for:

- Secrets and credentials.
- Unintended personal information.
- Unnecessary generated files.
- Missing documentation.
- Incorrect Git ignore rules.
- Missing academic process evidence.

If the review passes, create the initial local Git commit as a recovery checkpoint.

Use a meaningful commit message.

Do not create or publish a remote repository during this phase.

### 8. Final verification

Execute actual tests to verify that:

- Routine project operations can run automatically.
- Destructive operations remain restricted.
- Agent responsibilities remain separated.
- LaTeX compilation works.
- Python tests work.
- Git operations work locally.
- Project documentation is preserved.

Clearly distinguish verified protections from limitations that cannot be guaranteed.

### 9. Completion report

At completion, provide a concise summary containing:

- Completed tasks.
- Created and modified files.
- Automatically permitted operations.
- Blocked operations.
- Actual verification results.
- Git checkpoint status.
- Remaining limitations.
- Outstanding decisions requiring human approval.
- Recommended next steps.

Execute the tasks rather than merely describing them.

Do not begin writing the final academic report yet.

Continue autonomously for as long as possible within the approved project scope.
```
