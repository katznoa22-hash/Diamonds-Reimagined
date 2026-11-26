# Prompt 02: Safe Automation Permissions

- **Date:** 2026-11-26
- **Given to:** Claude Code 2.1.332 (Claude Opus 5.5), on Noa's computer
- **Purpose:** Configure project-level permissions, deny rules, and guard hooks for safe automation
- **Result:** See `docs/automation-permissions.md`

---

```text
Configure safe, project-specific automation permissions for the Diamonds Reimagined project.

Before making changes, inspect the existing project settings and verify which permission rules are supported by the installed Claude Code version.

Requirements:

- Configure permissions at the project level, not globally.
- Automatically allow routine project-local file creation, reading, and editing where supported.
- Allow narrowly scoped, non-destructive Git inspection commands.
- Configure narrowly scoped permissions for Python tests and LaTeX compilation after inspecting the relevant scripts.
- Do not grant unrestricted PowerShell or Bash permissions.
- Deny known destructive commands, including Remove-Item, rm, rmdir, del, git clean, git reset --hard, and force-push operations.
- Require explicit human approval for file deletion, destructive overwrites, external uploads, software installation, global configuration changes, and access outside the project.
- Do not enable dangerously-skip-permissions.
- Inspect scripts/build.ps1, especially its Clean option, for potentially destructive behavior.
- Verify that Detector and Red Team cannot modify project source files through shell tools.
- Do not expose credentials or authentication tokens.
- Do not commit or push changes yet.

Save this exact prompt in prompts/02-safe-automation-permissions.md.

Document the permission configuration, decisions, verification results, and remaining limitations in docs/automation-permissions.md.

Also verify that the original initialization prompt was saved exactly as provided.

Execute the supported configuration changes and report what will now run automatically, what still requires approval, and which safety restrictions cannot be guaranteed.

Do not start writing the report yet.
```
