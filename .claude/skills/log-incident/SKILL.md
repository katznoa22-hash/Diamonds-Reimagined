---
name: log-incident
description: Open a new incident report in incidents/ from the template. Use when a build breaks, a regression appears, a critical red-team finding is raised, or an integrity or security problem is discovered.
---

# Log an incident

1. Pick the next ID: list `incidents/INC-*.md` and take today's date (`YYYYMMDD`) plus the next two-digit sequence number.
2. Copy `incidents/TEMPLATE.md` to `incidents/INC-YYYYMMDD-NN-short-slug.md`.
3. Fill in only the facts you can back with evidence. Set unknown fields to `unknown`.
4. Hand off to the `incident-investigator` agent for the root-cause analysis if it hasn't been done.
5. Add a row to the index table in `incidents/README.md`.
