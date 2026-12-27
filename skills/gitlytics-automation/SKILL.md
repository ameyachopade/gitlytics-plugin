---
name: gitlytics-automation
description: >-
  Set up automated GitHub traffic archiving, the reusable `gitlytics-gate` PR
  Risk Gate Action, `.pre-commit-hooks.yaml`, `gitlytics audit` / `gate` /
  `release-check` / zero-secret OIDC `coverage upload`, local CLI CSV vault
  syncs (`gitlytics sync`), `.gitlytics.yml` guardrails (`deny_new_cycles`,
  `forbidden_imports`), Signed Outbound Webhooks (`X-Gitlytics-Signature-256`),
  and safe self-hosted `gitlytics dashboard` deployments. Trigger whenever the
  user wants to back up GitHub traffic automatically, add CI risk gates or
  pre-commit hooks, configure `.gitlytics.yml`, schedule cron syncs, or
  self-host the local dashboard.
user-invocable: true
---

# Gitlytics Automation & Archiving Skill

Automate indefinite GitHub traffic archiving, declarative `.gitlytics.yml` risk gating (`gitlytics v0.14.0+`, 13 commands), and safe local/self-hosted deployments without leaking secrets.

## Security Rules

1. **Never hardcode tokens** in workflow YAML, scripts, or committed files. Use `${{ secrets.TRAFFIC_TOKEN }}` in GitHub Actions and `GITLYTICS_TOKEN` in local environment variables.
2. **Loopback dashboard safety:** `gitlytics dashboard` binds to `127.0.0.1` by default. Never add `--public-bind` unless explicitly behind an authenticated reverse proxy / private VPN.
3. **Private repo hygiene:** Default to `include_private: "false"` in the GitHub Action and `--public-only` in local syncs when committing CSV/JSON archives to public repositories.
4. **Hardened headless CI MCP:** Send `X-MCP-Readonly: true` for read-only jobs and `X-MCP-Lockdown: true` when processing untrusted external PRs or repositories.

## Workflow

1. **Defeat the 14-day traffic cliff** using the SHA-pinned GitHub Action (`ameyachopade/gitlytics-github-traffic-automation@dd5343ccd5c292bad69bddb4d755dd67c7cdf878 # v1.2.0` on `0 0 1,8,15,22 * *`) or local `gitlytics sync` / `npx @gitlytics/cli sync` (interchangeable 22-column CSV vault).
2. **Wire PR Risk Gating & Audits (`gitlytics v0.14.0+`):**
   - Pre-commit: `.pre-commit-hooks.yaml` (`id: gitlytics-risk-gate`)
   - CI PR Check: `ameyachopade/gitlytics/gate@main` (`advisory` or `blocking`, optional `upload-sarif: "true"`)
   - Local commands: `gitlytics audit . --days 90 --json`, `gitlytics gate --staged --json`, `gitlytics release-check`, and zero-secret OIDC `gitlytics coverage upload`.
3. **Add `.gitlytics.yml`** guardrails (`deny_new_cycles`, `forbidden_imports`, path-glob rules).
4. **Configure Signed Outbound Webhooks** (`X-Gitlytics-Signature-256`) or local stdio MCP flags (`--readonly`, `--lockdown`, `--toolsets vault,git,widgets`, `--exclude-tools`).

See [references/automation-templates.md](references/automation-templates.md) for copy-paste YAML, `.gitlytics.yml`, SDK, and dashboard templates.
