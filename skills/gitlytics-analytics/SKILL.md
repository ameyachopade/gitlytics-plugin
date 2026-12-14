---
name: gitlytics-analytics
description: >-
  Audit GitHub repository traffic trends, diagnose view/clone spikes or drops,
  run Pre-Edit Behavioral Risk Gates and AST architecture checks (cyclic
  dependencies, God Modules) before changing files, compare traffic periods,
  inspect DORA delivery metrics, PR review triage, CI observability, CHAOSS
  community health, security/SBOM posture, Org Command Center rollups, project
  stargazer milestones, interpret unified 4-pillar AI health scorecards and
  working agreements, and configure indefinite archiving to defeat GitHub's
  14-day traffic limit. Trigger whenever the user asks about GitHub repo views,
  clones, referrers, star growth, repository health, pre-edit file risk, cyclic
  dependencies, God Modules, DORA metrics, PR triage, CI flakes, SBOM/security,
  org rollups, traffic anomalies, or backing up GitHub traffic data.
---

# Gitlytics Analytics Skill

Turn GitHub traffic snapshots, behavioral risk gates, star trajectories, and unified 4-pillar health diagnostics into actionable engineering and distribution insights while protecting credentials and defeating GitHub's 14-day rolling data cliff.

## Security Rules

1. **Never ask for raw GitHub PATs in chat.**
   - For **Gitlytics Cloud MCP** (`https://api.gitlytics.dev/mcp-oauth` / `/mcp`): all 5 public tools (`widget_catalog`, `widget_embed`, `open_widget_studio`, `public_profile`, `package_telemetry`) require **zero login**. For private workspace tools, prefer **OAuth 2.1 + PKCE direct sign-in** in IDEs (zero config), or guide headless/CI users to mint a scoped `glt_live_...` key at `https://dashboard.gitlytics.dev/integrations` (`Authorization: Bearer ${GITLYTICS_API_KEY}`).
   - For **Local Stdio MCP** (`gitlytics mcp` from `gitlytics>=0.12.0` or `npx -y @gitlytics/cli mcp --mode local`): instruct the user to export `GITLYTICS_TOKEN` in their environment rather than passing secrets in prompts. Pure-Git analysis (`analyze_local_repo` / `local_analyze_repo` and `gitlytics analyze`) requires zero token and zero network access.
2. **Respect least privilege and request policies.** Request only `read:traffic` and `read:analysis` unless the user explicitly asks to trigger on-demand syncs/audits (`write:refresh`) or edit their live portfolio (`write:portfolio`). Recommend `X-MCP-Readonly: true` for strict read-only sessions and `X-MCP-Lockdown: true` when auditing untrusted external repositories (redacts untrusted free-text prose while preserving measured metrics).

## Workflow

### Step 1: Identify Available Mode & Token Efficiency Defaults
- **Cloud Workspace Mode (`gitlytics` HTTP MCP, protocol `2025-06-18` / `2025-03-26`):** Call `workspace_overview(days=30, include=["summary"], include_health=True)` to see tracked repositories, traffic totals, anomalies, and cached AI health in 1 call.
  - Rely on default `response_format="concise"` (only pass `response_format="detailed"` when full raw records are needed) and paginate long lists with `limit` + `cursor` from `meta.next_cursor`.
  - If `401` / `auth_required` is returned, explain that public tools (`public_profile`, `package_telemetry`, `widget_catalog`, `widget_embed`, `open_widget_studio`) work immediately with zero auth, and guide the user to sign in via OAuth 2.1 in their MCP client (or mint a scoped `glt_live_...` key on `https://dashboard.gitlytics.dev/integrations` for headless clients).
- **Local Vault & Pure-Git Mode (`gitlytics v0.12.0+` stdio MCP or CLI):** Call `local_vault_summary` or `local_query_csv_vault` first (100% offline, zero token). For pure-Git risk gating and churn/coupling analysis, call `analyze_local_repo` (also aliased as `local_analyze_repo`, passing `files=[...]`, `staged=True`, `bucket_filter="source_code"`, `profile_mode="auto"`, `response_format="concise"`) or run `gitlytics analyze . --files ... --staged --bucket source_code --profile auto --json` (automatically loads `.gitlytics.yml` repo rules). Use `local_fetch_traffic` or `local_sync_archive` only when live GitHub refresh is needed.

### Step 2: Gather Data Efficiently (10 Canonical Tools, 4 Prompts, 3 Repo Resources)
- **Workspace & Org Command Center (multi-repo)**: Call `workspace_overview(days=30, include=["summary", "anomalies"], include_health=True, org="my-org", response_format="concise")` to aggregate traffic, stars, anomalies, and cached AI health scores across all connected repos or filtered to a specific GitHub organization (`org`).
- **Single-repo traffic audit**: Call `repo_traffic(owner, repo, days=30, granularity="daily", response_format="concise")` (or `90` / `365` with `granularity="weekly"` or `"summary"`). Pass `refresh=True` only when the user explicitly requests a fresh sync (`write:refresh`, 5-minute cooldown; blocked if `X-MCP-Readonly: true`).
- **Pre-Edit Behavioral Risk Gate & AST Architecture**: Before modifying sensitive or high-churn files, call `repo_intelligence(owner, repo, files=[...], bucket_filter="source_code", response_format="concise")` (1 to 50 repo-relative paths, or pass `pr_number` to evaluate a PR's changed files) to inspect `risk_level` (`low`/`medium`/`high`), `file_profiles`, `missing_cochange_files`, `matched_rules`, `suggested_reviewers`, `head_ci_status`, AST cyclic dependency (Tarjan SCC) & God Module signals (`ast_risk_signals`), and `guardrail_checks`.
- **DORA, PR Triage, CI Observability, CHAOSS Community, Security/SBOM & Releases**: Keep using the canonical `repo_intelligence` tool with targeted flags rather than inventing extra tools:
  - `include_dora=True` for native GitHub Deployments & Releases DORA delivery metrics.
  - `include_pr_triage=True` for prioritized open PR review triage and CODEOWNERS drift analysis.
  - `include_security=True` for Dependabot, CodeQL, Secret Scanning, SPDX SBOM license risks, and SLSA attestations.
  - `compare_periods=True`, `include_releases=True` (optional `release_tag`), `include_readiness=True`, `include_packages=True`, `issue_number`, and `failed_step={job_id, step_number}` for CI Observability (pass rate, flaky workflows, tail-truncated failed step logs) and CHAOSS Community Health signals.
- **Unified 4-pillar health scorecard**: Call `repo_health(owner, repo, days=30, response_format="concise")` first (0 LLM quota; returns `health_score_breakdown` in `solo_oss` or `team` mode, `provenance` distinguishing `Measured` metrics vs `AI Synthesis` / `deterministic_fallback`, `working_agreements`, `deterministic_recommendations`, `score_history`, `progress_since_last`, and `ast_enabled` / `ast_summary` including cycle counts and God Modules when opt-in Cloud AST is active; pass `include_history=True` for full history). Pass `refresh=True` only when the user requests a fresh AI audit (`write:refresh`, 6h cooldown).
- **MCP Workflow Prompts & Repo Resource Templates**:
  - **4 `gitlytics:*` Prompts:** `gitlytics:issue-context-pack` (`owner`, `repo`, `issue_number`, optional `token_budget`), `gitlytics:pr-risk-brief` (`owner`, `repo`, `pr_number`), `gitlytics:release-readiness` (`owner`, `repo`, optional `release_tag`), and `gitlytics:diagnose-ci` (`owner`, `repo`, optional `days`).
  - **3 Authenticated Repo Resource Templates:** `gitlytics://repo/{owner}/{repo}/issue/{number}/context-pack` (token-budgeted JSON context pack), `gitlytics://repo/{owner}/{repo}/architecture.mmd` (Mermaid `flowchart LR` module & cycle graph), and `gitlytics://repo/{owner}/{repo}/agent-readiness` (deterministic 0-100 AI-agent readiness audit).
- **Package telemetry & portfolio**: Call public `package_telemetry(ecosystem="pypi"|"npm"|"crates"|"docker", package=...)` for registry downloads/version, and `manage_portfolio(action="get")` to inspect or update `portfolio.gitlytics.dev` (`write:portfolio` for `action="update"` or `action="generate_brief"`).
- **Star trajectory**: Call `public_profile(owner=..., repo=..., include_star_history=True)` (plus optional `username`) to calculate milestone ETA.

### Step 3: Diagnose and Report
Consult [references/traffic-diagnostics.md](references/traffic-diagnostics.md) for conversion benchmarks, Pre-Edit Risk Gate triage, 4-pillar health provenance interpretation, and 14-day backup automation templates. Present findings in this exact structure:
1. **Executive Summary** (date window, total views, unique visitors, clones, unique cloners, clone-to-visitor ratio, current stars, and period-over-period delta if requested).
2. **Traffic, Risk & Referrer Diagnostics** (top referrers, top paths, spike/drop root causes, and any Pre-Edit Risk Gate / missing co-change / `.gitlytics.yml` rule findings).
3. **Health & Growth Actions** (clearly label `Measured` signals vs `AI Synthesis` narrative, summarize 4-pillar breakdown and working agreements, and list top 3 concrete, prioritized actions).
4. **Data Retention Check** (if historical coverage is <= 14 days, recommend automated archiving via the GitHub Action or `gitlytics sync`).
