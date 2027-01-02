---
name: gitlytics-security
description: >-
  Audit repository security via `repo_security` (Deep Scan SAST/AST/taint,
  SCA reachability, org-wide SBOM Supply Chain Impact, SARIF exports, patch
  previews, Draft Fix PRs). Trigger for vulnerabilities, CVEs, or security alerts.
user-invocable: true
---

# Gitlytics Security Skill

Prioritize and remediate real, reachable security vulnerabilities with `repo_security` and the Guard & Security view (including AI Health) in the unified Gitlytics MCP App (`ui://gitlytics/guard-security.html`).

## Platform facts

- Python CLI `gitlytics` 0.16.0 ships 26 commands: `gate`, `fetch`, `sync`, `dashboard`, `stars`, `doctor`, `report`, `analyze`, `audit`, `hook`, `test-impact`, `mcp`, `release-check`, `coverage`, `setup`, `init`, `context`, `explain-risk`, `changes`, `hotspots`, `ownership`, `coupling`, `compare`, `summary`, `workspace`, and `vault`.
- The plugin ships 7 Agent Skills: `gitlytics-setup`, `gitlytics-security`, `gitlytics-guard`, `gitlytics-triage`, `gitlytics-analytics`, `gitlytics-automation`, and `gitlytics-showcase`.
- Hosted MCP exposes 1 unified Gitlytics MCP App with 4 views: Workspace & Triage, Guard & Security, Portfolio Preview, and Widget Studio.
- Python local MCP exposes 11 `local_*` tools. Node local MCP exposes 10 `local_*` tools.
- Hosted workspace capabilities start on by default. Workspace admins can disable a module with an explicit override.

## Security & Approval Rules

1. **Least-privilege scopes:** Read actions require `read:security`; mutating actions require `write:security`.
2. **Require explicit human approval before any write action:** Always confirm with the user before calling `trigger_scan`, `cancel_scan`, `update_finding`, or `create_fix_pr`. Preview patches safely with `generate_fix` before opening any Draft Fix PR.
3. **Never expose raw secrets:** Keep secret snippets masked; never ask for tokens or credentials in chat.
4. **Untrusted repo defense:** Recommend `X-MCP-Readonly: true` for pure audits and `X-MCP-Lockdown: true` when inspecting untrusted third-party repositories.

## Exact `repo_security` Actions

- **Read (`read:security`):**
  - `overview` - Fetch scan posture, severity summary, and findings list (default `response_format="concise"`, paginate via `limit`/`cursor`).
  - `supply_chain_impact` - Query org/workspace-wide SBOM exposure for a vulnerable package across all scanned repositories.
  - `sarif` - Retrieve SARIF 2.1.0 output for CI/code-scanning workflows.
  - `learnings` - List documented repository suppression rules and false-positive learnings.
- **Write (`write:security`, approval required):**
  - `trigger_scan` - Start a fresh Deep Scan or delta scan.
  - `cancel_scan` - Cancel an active running scan.
  - `update_finding` - Update status (e.g. dismissed/resolved) with clear rationale.
  - `generate_fix` - Preview a syntax-verified fix (25 deterministic code patchers + 5 manifest dependency fixers, or optional BYOK fallback).
  - `create_fix_pr` - Open a Draft Fix PR for approved remediation.

## Workflow

1. Start with `repo_security(action="overview", owner=..., repo=..., response_format="concise")`.
2. Prioritize by **reachability first** (3-state SCA: `reachable` > `potentially_reachable` > `unreachable`) and severity (`critical` > `high` > `medium` > `low`).
3. If a vulnerable dependency is involved, run `repo_security(action="supply_chain_impact", ...)` to measure blast radius across the workspace.
4. Check `repo_security(action="learnings", ...)` so previously triaged false positives are not re-flagged as surprises.
5. Present a concise remediation table and ask for explicit approval before calling `generate_fix` / `create_fix_pr` / `update_finding`.
