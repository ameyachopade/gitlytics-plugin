---
name: gitlytics-analytics
description: >-
  Audit GitHub repository traffic trends, diagnose view/clone spikes or drops,
  run Pre-Edit Behavioral Risk Gates and AST architecture checks (cyclic
  dependencies, God Modules) before changing files, compare traffic periods,
  inspect DORA delivery metrics, PR review triage, CI observability, CHAOSS
  community health, security & guard status, triage inbox items, Org Command
  Center rollups, project stargazer milestones, interpret unified 4-pillar AI
  health scorecards and working agreements, and configure indefinite archiving
  to defeat GitHub's 14-day traffic limit. Trigger whenever the user asks about
  GitHub repo views, clones, referrers, star growth, repository health,
  pre-edit file risk, cyclic dependencies, God Modules, DORA metrics, PR
  triage, CI flakes, supply-chain impact, PR walkthroughs, org rollups, traffic
  anomalies, or backing up GitHub traffic data.
---

# Gitlytics Analytics Skill

Turn GitHub traffic snapshots, behavioral risk gates, star trajectories, security/guard summaries, triage inbox workflows, and unified 4-pillar health diagnostics into actionable engineering and distribution insights while protecting credentials and defeating GitHub's 14-day rolling data cliff.

## Security Rules

1. **Never ask for raw GitHub PATs in chat.**
   - For **Gitlytics Cloud MCP** (`https://api.gitlytics.dev/mcp-oauth` / `/mcp`): all 4 public tools (`widgets`, `gitlytics_docs`, `public_profile`, `package_telemetry`) require **zero login**. For private workspace tools, prefer **OAuth 2.1 direct sign-in** in IDEs (zero config), or guide headless/CI users to mint a scoped `glt_live_...` key at `https://dashboard.gitlytics.dev/integrations` (`Authorization: Bearer ${GITLYTICS_API_KEY}`).
   - For **Local Stdio MCP** (`gitlytics mcp` from `gitlytics>=0.14.0` or `npx -y @gitlytics/cli mcp --mode local`): instruct the user to export `GITLYTICS_TOKEN` in their environment rather than passing secrets in prompts. Pure-Git analysis (`local_repo_analyze`, `local_gate_check`, `local_release_check`, `local_repo_audit`, and `gitlytics analyze` / `audit`) requires zero token and zero network access.
2. **Respect least privilege, toolsets, and request policies.** Request only `read:traffic` and `read:analysis` unless the user explicitly asks to trigger refreshes (`write:refresh`), manage security findings (`read:security` / `write:security`), manage guard reviews (`read:guard` / `write:guard`), triage inbox items (`read:triage` / `write:triage`), or edit their live portfolio (`write:portfolio`). Use composable toolsets (`core`, `security`, `triage`, `showcase`, `docs`) via `X-MCP-Toolsets` or `/mcp/x/{toolset}`, `X-MCP-Readonly: true` for strict read-only sessions, and `X-MCP-Lockdown: true` when auditing untrusted external repositories.

## Workflow

### Step 1: Identify Available Mode & Token Efficiency Defaults
- **Cloud Workspace Mode (`gitlytics` HTTP MCP, protocol `2025-06-18` / `2025-03-26`):** Call `workspace_overview(action="overview", days=30, include=["summary"], include_health=True)` to see tracked repositories, traffic totals, anomalies, and cached AI health in 1 call, or `workspace_overview(action="repo_brief", owner=..., repo=...)` for a single-call executive repository brief.
  - Rely on default `response_format="concise"` (only pass `response_format="detailed"` when full raw records are needed) and paginate long lists with `limit` + `cursor` from `meta.next_cursor`.
  - Use `gitlytics_docs(query=...)` anytime you need curated public Gitlytics documentation offline with zero login.
  - If `401` / `auth_required` is returned, explain that public tools (`widgets`, `gitlytics_docs`, `public_profile`, `package_telemetry`) work immediately with zero auth, and guide the user to sign in via OAuth 2.1 in their MCP client (or mint a scoped `glt_live_...` key on `https://dashboard.gitlytics.dev/integrations` for headless clients).
- **Local Vault & Pure-Git Mode (`gitlytics v0.14.0+` stdio MCP or CLI):** Call `local_vault_summary` or `local_query_csv_vault` first (100% offline, zero token). For pure-Git risk gating, audits, and release checks, call `local_repo_analyze` (with `files=[...]`, `staged=True`, `bucket_filter="source_code"`, `profile_mode="auto"`, `response_format="concise"`), `local_gate_check`, `local_release_check`, or `local_repo_audit`, or run `gitlytics analyze . --files ... --staged --json` / `gitlytics audit . --days 90 --json`. Use `local_fetch_traffic` or `local_sync_archive` only when live GitHub refresh is needed.

### Step 2: Gather Data Efficiently (12 Canonical Cloud Tools, 5 Toolsets, 4 Prompts, 3 Repo Resources)
- **Workspace & Org Command Center (multi-repo)**: Call `workspace_overview(action="overview", days=30, include=["summary", "anomalies"], include_health=True, org="my-org", response_format="concise")`, or `workspace_overview(action="repo_brief", owner=..., repo=...)` for a single-repo executive summary.
- **Single-repo traffic audit**: Call `repo_traffic(owner, repo, days=30, granularity="daily", response_format="concise")` (or `90` / `365` with `granularity="weekly"` or `"summary"`). Pass `refresh=True` only when the user explicitly requests a fresh sync (`write:refresh`, 5-minute cooldown; blocked if `X-MCP-Readonly: true`).
- **Pre-Edit Behavioral Risk Gate & AST Architecture**: Before modifying sensitive or high-churn files, call `repo_intelligence(owner, repo, files=[...], bucket_filter="source_code", response_format="concise")` (1 to 50 repo-relative paths, or pass `pr_number` to evaluate a PR's changed files) to inspect `risk_level` (`low`/`medium`/`high`), `file_profiles`, `missing_cochange_files`, `matched_rules`, `suggested_reviewers`, `head_ci_status`, AST cyclic dependency & God Module signals (`ast_risk_signals`), and `guardrail_checks`.
- **DORA, PR Triage, CI Observability, CHAOSS Community, Security/SBOM & Releases**: Use `repo_intelligence` flags (`include_dora=True`, `include_pr_triage=True`, `include_security=True`, `compare_periods=True`, `include_releases=True`, optional `release_tag`, `include_readiness=True`, `include_packages=True`, `issue_number`, `failed_step={job_id, step_number}`).
- **Security Findings & Supply Chain Impact (`repo_security`)**: Call `repo_security(owner, repo, action="overview"|"sarif"|"learnings")` (`read:security`), or `repo_security(action="supply_chain_impact", package=..., ecosystem=..., version=..., advisory_id=...)` for workspace-wide SBOM impact. Mutating actions (`trigger_scan`, `cancel_scan`, `update_finding`, `generate_fix`, `create_fix_pr`) require `write:security` and are blocked by `X-MCP-Readonly: true`.
- **Code Guard, PR Walkthroughs & Pre-Merge Checks (`repo_guard`)**: Call `repo_guard(owner, repo, action="policy"|"threads"|"pr_walkthrough"|"pre_merge_checks", pr_number=...)` (`read:guard`). Mutating actions (`run`, `post_suggestion`, `create_fix_pr`) require `write:guard` and are blocked by `X-MCP-Readonly: true`.
- **Triage Inbox (`workspace_triage`)**: Call `workspace_triage(action="inbox"|"collaborators"|"list_automations"|"preview_automation", ...)` (`read:triage`). Mutating actions (`assign_reviewer`, `mark_triaged`, `assign_issue`, `update_issue_labels`, `bulk_mark_triaged`, `set_priority`) require `write:triage` and are blocked by `X-MCP-Readonly: true`.
- **Unified 4-pillar health scorecard**: Call `repo_health(owner, repo, days=30, response_format="concise")` first (0 LLM quota; returns `health_score_breakdown` in `solo_oss` or `team` mode, `provenance` distinguishing `Measured` metrics vs `AI Synthesis` / `deterministic_fallback`, `working_agreements`, `deterministic_recommendations`, `score_history`, `progress_since_last`, and `ast_enabled` / `ast_summary`; pass `include_history=True` for full history). Pass `refresh=True` only when the user requests a fresh AI audit (`write:refresh`, 6h cooldown).
- **MCP Workflow Prompts & Repo Resource Templates**:
  - **4 `gitlytics:*` Prompts:** `gitlytics:issue-context-pack`, `gitlytics:pr-risk-brief`, `gitlytics:release-readiness`, and `gitlytics:diagnose-ci`.
  - **3 Authenticated Repo Resource Templates:** `gitlytics://repo/{owner}/{repo}/issue/{number}/context-pack`, `gitlytics://repo/{owner}/{repo}/architecture.mmd`, and `gitlytics://repo/{owner}/{repo}/agent-readiness`.
- **Package telemetry & portfolio**: Call public `package_telemetry(ecosystem="pypi"|"npm"|"crates"|"docker", package=...)` for registry downloads/version, and `portfolio(action="get")` to inspect or update `portfolio.gitlytics.dev` (`write:portfolio` for `action="update"` or `action="generate_brief"`).
- **Star trajectory**: Call `public_profile(owner=..., repo=..., include_star_history=True)` (plus optional `username`) to calculate milestone ETA.

### Step 3: Diagnose and Report
Consult [references/traffic-diagnostics.md](references/traffic-diagnostics.md) for conversion benchmarks, Pre-Edit Risk Gate triage, 4-pillar health provenance interpretation, and 14-day backup automation templates. Present findings in this exact structure:
1. **Executive Summary** (date window, total views, unique visitors, clones, unique cloners, clone-to-visitor ratio, current stars, and period-over-period delta if requested).
2. **Traffic, Risk & Referrer Diagnostics** (top referrers, top paths, spike/drop root causes, and any Pre-Edit Risk Gate / missing co-change / `.gitlytics.yml` rule findings).
3. **Health & Growth Actions** (clearly label `Measured` signals vs `AI Synthesis` narrative, summarize 4-pillar breakdown and working agreements, and list top 3 concrete, prioritized actions).
4. **Data Retention Check** (if historical coverage is <= 14 days, recommend automated archiving via the GitHub Action or `gitlytics sync`).
