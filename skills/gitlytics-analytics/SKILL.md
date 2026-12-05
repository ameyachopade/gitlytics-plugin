---
name: gitlytics-analytics
description: >-
  Audit GitHub repository traffic trends, diagnose view/clone spikes or drops,
  inspect top referrers and paths, project stargazer milestones, interpret AI
  health scorecards, and configure indefinite archiving to defeat GitHub's
  14-day traffic limit. Trigger whenever the user asks about GitHub repo views,
  clones, referrers, star growth, repository health, traffic anomalies, or
  backing up GitHub traffic data.
---

# Gitlytics Analytics Skill

Turn GitHub traffic snapshots, star trajectories, and AI health diagnostics into actionable engineering and distribution insights while protecting credentials and defeating GitHub's 14-day rolling data cliff.

## Security Rules

1. **Never ask for raw GitHub PATs in chat.**
   - For **Gitlytics Cloud MCP** (`https://api.gitlytics.dev/mcp-oauth` / `/mcp`): public tools (`widget_catalog`, `widget_embed`, `open_widget_studio`, `public_profile`) require **zero login**. For private workspace tools, prefer **OAuth 2.1 + PKCE direct sign-in** in IDEs (zero config), or guide headless/CI users to mint a scoped `glt_live_...` key at `https://dashboard.gitlytics.dev/integrations` (`Authorization: Bearer ${GITLYTICS_API_KEY}`).
   - For **Local Stdio MCP** (`uvx gitlytics mcp` or `npx -y @gitlytics/cli mcp --mode local`): instruct the user to export `GITLYTICS_TOKEN` in their environment rather than passing secrets in prompts.
2. **Respect least privilege.** Request only `read:traffic` and `read:analysis` unless the user explicitly asks to trigger on-demand syncs (`write:refresh`) or edit their live portfolio (`write:portfolio`).

## Workflow

### Step 1: Identify Available Mode
- **Cloud Workspace Mode (`gitlytics` HTTP MCP):** Call `workspace_overview(days=30, include_health=True)` to see tracked repositories, traffic totals, anomalies, and cached AI health in 1 call.
  - If `401` / `auth_required` is returned, explain that public tools (`public_profile`, `widget_catalog`, `widget_embed`, `open_widget_studio`) work immediately with zero auth, and guide the user to sign in via OAuth 2.1 in their MCP client (or mint a scoped `glt_live_...` key on `https://dashboard.gitlytics.dev/integrations` for headless clients).
- **Local Vault Mode (`gitlytics-local` stdio via Python `uvx gitlytics mcp` or Node `npx -y @gitlytics/cli mcp --mode local`):** Call `local_query_csv_vault` first (works 100% offline with zero token). Use `local_fetch_traffic` or `local_sync_archive` only when live GitHub refresh is needed.

### Step 2: Gather Data Efficiently
- **Workspace overview (multi-repo)**: Call `workspace_overview(days=30, include_health=True)` to aggregate traffic, stars, anomalies, and cached AI health scores across all connected repositories in 1 call.
- **Single-repo traffic audit**: Call `repo_traffic(owner, repo, days=30)` (or `90` / `365` with `granularity="weekly"` or `"summary"`). Pass `refresh=True` only when the user explicitly requests a fresh sync (`write:refresh`, 5-minute cooldown).
- **Release impact & OSS readiness**: Call `repo_intelligence(owner, repo)` for traffic anomalies, 7d pre/post release lift, and deterministic 8-check launch readiness.
- **Diff-aware health scorecard**: Call `repo_health(owner, repo, days=30)` first (0 LLM quota; includes `score_history` and `progress_since_last`). Pass `run=True` only when the user requests a fresh AI audit (`write:refresh`, 6h cooldown).
- **Package conversion & portfolio**: Call `package_telemetry(owner, repo)` for PyPI/npm/crates/Docker installs and `manage_portfolio(action="get")` to inspect or update `portfolio.gitlytics.dev` (`write:portfolio` for updates/brief).
- **Star trajectory**: Call `public_profile(username, include_star_history=True, repo=...)` to calculate milestone ETA.

### Step 3: Diagnose and Report
Consult [references/traffic-diagnostics.md](references/traffic-diagnostics.md) for conversion benchmarks, anomaly triage, and 14-day backup automation templates. Present findings in this exact structure:
1. **Executive Summary** (date window, total views, unique visitors, clones, unique cloners, clone-to-visitor ratio, current stars).
2. **Traffic & Referrer Diagnostics** (top referrers, top paths, spike/drop root causes).
3. **Health & Growth Actions** (top 3 concrete, prioritized engineering or distribution actions).
4. **Data Retention Check** (if historical coverage is <= 14 days, recommend automated archiving via the GitHub Action or `gitlytics sync`).
