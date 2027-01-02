---
name: gitlytics-automation
description: >-
  Set up GitHub traffic archiving, CI PR risk gates, `.gitlytics.yml`
  guardrails, pre-commit hooks, OIDC coverage uploads, webhooks, and local
  dashboards. Trigger for traffic backups, CI gates, or self-hosted setups.
user-invocable: true
---

# Gitlytics Automation & Archiving Skill

Automate indefinite GitHub traffic archiving, declarative `.gitlytics.yml` risk gating (`gitlytics v0.16.0+`, 26 commands), and safe local/self-hosted deployments without leaking secrets.

## Platform facts

- Python CLI `gitlytics` 0.16.0 ships 26 commands: `gate`, `fetch`, `sync`, `dashboard`, `stars`, `doctor`, `report`, `analyze`, `audit`, `hook`, `test-impact`, `mcp`, `release-check`, `coverage`, `setup`, `init`, `context`, `explain-risk`, `changes`, `hotspots`, `ownership`, `coupling`, `compare`, `summary`, `workspace`, and `vault`.
- The plugin ships 7 Agent Skills: `gitlytics-setup`, `gitlytics-security`, `gitlytics-guard`, `gitlytics-triage`, `gitlytics-analytics`, `gitlytics-automation`, and `gitlytics-showcase`.
- Hosted MCP exposes 1 unified Gitlytics MCP App with 4 views: Workspace & Triage, Guard & Security, Portfolio Preview, and Widget Studio.
- Python local MCP exposes 11 `local_*` tools. Node local MCP exposes 10 `local_*` tools.
- Hosted workspace capabilities start on by default. Workspace admins can disable a module with an explicit override.

## Security Rules

1. **Never hardcode tokens** in workflow YAML, scripts, or committed files. Use `${{ secrets.TRAFFIC_TOKEN }}` in GitHub Actions and `GITLYTICS_TOKEN` in local environment variables.
2. **Loopback dashboard safety:** `gitlytics dashboard` binds to `127.0.0.1` by default. Never add `--public-bind` unless explicitly behind an authenticated reverse proxy / private VPN.
3. **Private repo hygiene:** Default to `include_private: "false"` in the GitHub Action and `--public-only` in local syncs when committing CSV/JSON archives to public repositories.
4. **Hardened headless CI MCP:** Send `X-MCP-Readonly: true` for read-only jobs and `X-MCP-Lockdown: true` when processing untrusted external PRs or repositories.

## Workflow

1. **Defeat the 14-day traffic cliff** using the SHA-pinned GitHub Action (`ameyachopade/gitlytics-github-traffic-automation@dd5343ccd5c292bad69bddb4d755dd67c7cdf878 # v1.2.0` on `0 17 1,8,15,22 * *` with `actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2`) or local `gitlytics sync` / `npx @gitlytics/cli sync` (interchangeable 22-column CSV vault).
2. **Wire PR Risk Gating & Audits (`gitlytics v0.16.0+`):**
   - Pre-commit: `.pre-commit-hooks.yaml` (`id: gitlytics-risk-gate`)
   - CI PR Check: `ameyachopade/gitlytics/gate@main` (`advisory` or `blocking`, optional `upload-sarif: "true"`)
   - Local commands: `gitlytics audit . --days 90 --json`, `gitlytics hook install --agent cursor|claude|codex|all`, `gitlytics hook check`, `gitlytics test-impact --staged --json`, `gitlytics gate --staged --json`, `gitlytics release-check --expected-base-sha <sha>`, `gitlytics init --dry-run` (exits `0`; preview without `--dry-run` exits `2`; `--apply` prints first-run summary), and zero-secret OIDC `gitlytics coverage upload`. Set `GITLYTICS_GIT_CACHE=0` to disable the bounded HEAD/index-pure git cache.
3. **Add `.gitlytics.yml`** guardrails (`deny_new_cycles`, `forbidden_imports`, path-glob rules).
4. **Configure Signed Outbound Webhooks** (`X-Gitlytics-Signature-256`) or local stdio MCP flags (`--readonly`, `--lockdown`, `--toolsets vault,git,widgets`, `--exclude-tools`).

See [references/automation-templates.md](references/automation-templates.md) for copy-paste YAML, `.gitlytics.yml`, SDK, and dashboard templates.
