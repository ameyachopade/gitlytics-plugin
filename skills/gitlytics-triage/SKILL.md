---
name: gitlytics-triage
description: >-
  Manage Gitlytics Triage Inbox workflows via `workspace_triage` (prioritize
  PRs/issues, CODEOWNERS routing, automations, reviewer assignments, labels).
  Trigger for triage inbox, PR queue, or reviewer routing tasks.
user-invocable: true
---

# Gitlytics Triage Skill

Keep PR and issue queues moving with `workspace_triage` while protecting teams from accidental bulk mutations.

## Platform facts

- Python CLI `gitlytics` 0.16.0 ships 26 commands: `gate`, `fetch`, `sync`, `dashboard`, `stars`, `doctor`, `report`, `analyze`, `audit`, `hook`, `test-impact`, `mcp`, `release-check`, `coverage`, `setup`, `init`, `context`, `explain-risk`, `changes`, `hotspots`, `ownership`, `coupling`, `compare`, `summary`, `workspace`, and `vault`.
- The plugin ships 7 Agent Skills: `gitlytics-setup`, `gitlytics-security`, `gitlytics-guard`, `gitlytics-triage`, `gitlytics-analytics`, `gitlytics-automation`, and `gitlytics-showcase`.
- Hosted MCP exposes 1 unified Gitlytics MCP App with 4 views: Workspace & Triage, Guard & Security, Portfolio Preview, and Widget Studio.
- Python local MCP exposes 11 `local_*` tools. Node local MCP exposes 10 `local_*` tools.
- Hosted workspace capabilities start on by default. Workspace admins can disable a module with an explicit override.

## Security & Approval Rules

1. **Least-privilege scopes:** Read actions require `read:triage`; mutating actions require `write:triage`.
2. **Require explicit human confirmation before ANY write action** (`set_priority`, `assign_reviewer`, `assign_issue`, `update_issue_labels`, `mark_triaged`, and especially `bulk_mark_triaged`). Always list the exact items and values to be changed first.

## Exact `workspace_triage` Actions

- **Read (`read:triage`):**
  - `inbox` - Fetch prioritized PR and issue triage queue (default `response_format="concise"`, paginate with `limit`/`cursor`).
  - `collaborators` - List eligible reviewers and assignees.
  - `list_automations` - Inspect configured workspace triage rules/automations.
  - `preview_automation` - Dry-run an automation rule without applying changes.
- **Write (`write:triage`, approval required):**
  - `set_priority` - Update item priority.
  - `assign_reviewer` - Assign a PR reviewer.
  - `assign_issue` - Assign an issue owner.
  - `update_issue_labels` - Add or update labels on an issue.
  - `mark_triaged` - Mark one item triaged.
  - `bulk_mark_triaged` - Mark multiple items triaged (always show exact count and IDs for confirmation first).

## Workflow

1. Call `workspace_triage(action="inbox", response_format="concise")` to view pending items sorted by urgency.
2. Check `collaborators` (or `repo_intelligence(..., include_pr_triage=True)` for CODEOWNERS drift) before recommending reviewer or issue assignments.
3. For automation rules, always run `preview_automation` first.
4. Present proposed assignments, labels, priorities, or bulk triage updates in a compact table and wait for explicit approval before mutating.
