---
name: gitlytics-analytics
description: >-
  Audit GitHub traffic trends, 4-pillar repo health, DORA metrics, CI flakes,
  package downloads, AST cycles, and Pre-Edit Risk Gates. Trigger for repo
  views, clones, stars, health scorecards, or pre-edit file risk checks.
user-invocable: true
---

# Gitlytics Analytics Skill

Turn archived GitHub traffic snapshots, behavioral risk gates, star trajectories, package telemetry, and unified 4-pillar health scorecards into clear engineering and distribution insights.

*(For Deep Scan / SBOM use `gitlytics-security`; for PR reviews / walkthroughs use `gitlytics-guard`; for triage inbox queues use `gitlytics-triage`; for setup/auth use `gitlytics-setup`.)*

## Platform facts

- Python CLI `gitlytics` 0.16.0 ships 26 commands: `gate`, `fetch`, `sync`, `dashboard`, `stars`, `doctor`, `report`, `analyze`, `audit`, `hook`, `test-impact`, `mcp`, `release-check`, `coverage`, `setup`, `init`, `context`, `explain-risk`, `changes`, `hotspots`, `ownership`, `coupling`, `compare`, `summary`, `workspace`, and `vault`.
- The plugin ships 7 Agent Skills: `gitlytics-setup`, `gitlytics-security`, `gitlytics-guard`, `gitlytics-triage`, `gitlytics-analytics`, `gitlytics-automation`, and `gitlytics-showcase`.
- Hosted MCP exposes 1 unified Gitlytics MCP App with 4 views: Workspace & Triage, Guard & Security, Portfolio Preview, and Widget Studio.
- Python local MCP exposes 11 `local_*` tools. Node local MCP exposes 10 `local_*` tools.
- Hosted workspace capabilities start on by default. Workspace admins can disable a module with an explicit override.

## Security & Token Efficiency Rules

1. **Public vs private tools:** `public_profile`, `package_telemetry`, and `gitlytics_docs` require zero login. Private workspace tools use OAuth 2.1 (`https://api.gitlytics.dev/mcp-oauth`) or scoped `glt_live_...` keys (`read:traffic` / `read:analysis`, plus `write:refresh` for `refresh=True` on `repo_traffic` and `repo_health`). Never ask for raw GitHub PATs in chat.
2. **Default to `response_format="concise"`** and paginate long lists with `limit` + `cursor` from `meta.next_cursor`.
3. **Offline/local mode:** Use `local_vault_summary`, `local_query_csv_vault`, `local_star_history`, `local_repo_analyze`, `local_repo_audit`, and `local_test_impact` (zero token required for pure-Git analysis).

## Workflow

1. **Workspace & Executive Overview:** Call `workspace_overview(action="overview", days=30, include=["summary", "anomalies"], include_health=True)` for multi-repo health and anomalies, or `workspace_overview(action="repo_brief", owner=..., repo=...)` for a single-repo executive snapshot.
2. **Traffic Audit:** Call `repo_traffic(owner, repo, days=30, granularity="daily", response_format="concise")` (or `90` / `365` with `"weekly"` / `"summary"`). Only pass `refresh=True` when the user explicitly requests a fresh sync (`write:refresh`, 5m cooldown).
3. **Pre-Edit Behavioral Risk Gate & Intelligence:** Call `repo_intelligence(owner, repo, files=[...], bucket_filter="source_code")` (or `action="pr_brief"`, `action="release_readiness"`, `action="release_comparison"`, `action="outcomes"`, `compare_periods=True`, `include_dora=True`, `include_releases=True`, `include_readiness=True`, `include_packages=True`).
4. **4-Pillar Health Scorecard:** Call `repo_health(owner, repo, response_format="concise")` (only pass `refresh=True` when explicitly requested; requires `write:refresh`, 6h cooldown) and always distinguish **Measured** signals (`health_score_breakdown`, `working_agreements`, `deterministic_recommendations`) from **AI Synthesis** (`provenance.narrative`).
5. **Public Stars & Packages:** Use `public_profile` and `package_telemetry` (`pypi`, `npm`, `crates`, `docker`) without requiring login.

See [references/traffic-diagnostics.md](references/traffic-diagnostics.md) for metric ratios, spike/drop playbooks, and 4-pillar weighting.
