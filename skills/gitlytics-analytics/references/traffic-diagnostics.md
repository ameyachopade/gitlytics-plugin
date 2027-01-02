# GitHub Traffic Diagnostics, Behavioral Risk Gate & Health Playbook

## Core Traffic Metrics and Interpretation

| Metric / Ratio | Formula | What It Signals |
| :--- | :--- | :--- |
| **Unique Visitor Share** | `unique_visitors / views` | > 0.60 indicates broad new discovery (social/search); < 0.35 indicates repeat visits by existing users or contributors. |
| **Clone-to-Visitor Ratio** | `unique_cloners / unique_visitors` | > 0.25 signals strong developer intent or CI/CD automation; > 1.0 almost always indicates automated CI bots or mirror polling. |
| **Referrer Concentration** | `top_referrer_views / total_views` | > 0.70 from a single external source (HN, Reddit, X, blog) signals a spike that will decay unless README conversion converts visitors to stars/installs. |
| **Path Engagement** | Share of views on `/blob/.../README.md`, `/releases`, `/issues` | High `/releases` share shows active consumers; high root-only share with low clones suggests README onboarding friction. |

## Diagnosing Spikes, Drops & Period Deltas

1. **Sudden View Spike + Flat Clones**: External link/post drove curiosity, but install steps or hero clarity did not convert visitors. Check `top_referrer` and suggest adding a quick-start block and clear badges.
2. **Sudden Clone Spike + Flat Views**: CI pipeline, package build, or automated scraper polling the repo. Verify `unique_cloners` vs raw `clones`.
3. **Steady Drop Over > 14 Days**: Check `last_synced_at` first to ensure it is not a sync gap, then call `repo_intelligence(owner, repo, days=30, compare_periods=True, include_releases=True)` to compare current vs preceding window deltas and release lift. Use `action="release_readiness"` / `action="release_comparison"` for release reviews, and `action="pr_brief"` for focused PR risk summaries.

## Pre-Edit Behavioral Risk Gate (`repo_intelligence(files=[...])` & `gitlytics analyze`)

Before editing core or high-churn files, evaluate change risk via Cloud MCP `repo_intelligence(owner, repo, files=[...], bucket_filter="source_code")` (or structured actions `pr_brief`, `release_readiness`, `release_comparison`, `outcomes`) or offline via `gitlytics v0.16.0+` (`local_repo_analyze(files=[...], response_format="concise")`, `local_gate_check`, `local_repo_audit`, `local_test_impact`, or `gitlytics analyze --files ... --staged --json` / `gitlytics audit . --days 90 --json`):

- **`risk_level` (`low` / `medium` / `high`)**: Aggregated from hotspot rank, 14-day rework rate, inactive primary author (knowledge loss), missing temporal co-change partners, matched `.gitlytics.yml` rules, and failing `head_ci_status`.
- **`missing_cochange_files`**: Files historically edited alongside the target files (`coupling_ratio`, `shared_commits`) that are not yet in the planned change set.
- **`matched_rules`**: Declarative path-glob guardrails loaded from `.gitlytics.yml` (or workspace saved repo rules).
- **`suggested_reviewers` & `guardrail_checks`**: Recommended domain reviewers and concrete pre-merge checks.
- **`bucket_filter`**: Defaults to `source_code` so lockfiles, generated artifacts, and docs do not crowd out real code hotspots (also supports `tests`, `docs`, `config_manifest`, `generated_vendor`, `all`).

## Unified 4-Pillar Health Scorecard & Provenance (`repo_health`)

`repo_health` returns a transparent 4-pillar `health_score_breakdown` tailored to the repository's `profile_mode`:

- **`solo_oss` mode**: CI Reliability (30%), Code Stability (25%), OSS Readiness (25%), Activity & Releases (20%). Bus factor is surfaced only as an informational badge (never a scored penalty).
- **`team` mode**: PR Flow & Review (30%), CI Reliability (25%), Bus Factor & Knowledge (25%), Code Stability (20%).
- **Score labels**: `Excellent` (>= 80), `Good` (>= 65), `Fair` (>= 45), `Needs Attention` (< 45), or `Insufficient Data` (< 2 observed pillars).
- **Provenance (`provenance`)**: Always distinguish `Measured` signals (`provenance.metrics="measured"`, `health_score_breakdown`, `working_agreements`, `deterministic_recommendations`) from `AI Synthesis` (`provenance.narrative="ai_synthesis"`, `"stale_ai_synthesis"`, or `"deterministic_fallback"`).
- **Working Agreements (`working_agreements`)**: Threshold checks tailored to `solo_oss` (CI >= 90%, 14d rework <= 25%, OSS readiness >= 75%, active commit cadence <= 30d) or `team` (CI >= 90%, PR review coverage >= 80%, median merge <= 48h, bus factor >= 2, 14d rework <= 20%).

## MCP Toolsets & Request Security Policy Headers

- **5 Composable Cloud Toolsets (`X-MCP-Toolsets` or `/mcp/x/{toolset}`):** `core`, `security`, `triage`, `showcase`, `docs`.
- **`X-MCP-Readonly: true`**: Blocks write and live-refresh operations (including `write:refresh` calls) across `portfolio`, `repo_traffic(refresh=true)`, `repo_health(refresh=true)`, `repo_security`, `repo_guard`, and `workspace_triage` with `code="readonly_mode"`.
- **`X-MCP-Lockdown: true`**: Prompt-injection defense for auditing untrusted repositories; redacts free-text prose (bios, commit/PR bodies, release notes, AI narratives) while preserving measured metrics and setting `meta.lockdown_applied: true`.

## Defeating GitHub's 14-Day Traffic Cliff

### Option A: Companion GitHub Action (Recommended for Cloudless Archiving)
Add `.github/workflows/gitlytics-traffic.yml` running on a 7-day cadence (`0 17 1,8,15,22 * *`) with `actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2` and `ameyachopade/gitlytics-github-traffic-automation@dd5343ccd5c292bad69bddb4d755dd67c7cdf878 # v1.2.0` using a repository secret (`TRAFFIC_TOKEN` stored in GitHub Actions Secrets - never hardcoded) and `include_private: "false"`.

### Option B: Local Scheduled Cron & Pure-Git Analysis (`gitlytics v0.16.0+` CLI)
```bash
export GITLYTICS_TOKEN="your_token_in_env_only"
gitlytics sync --data-dir "./data" --public-only --schedule-cron "0 23 * * *"

# Pure-Git offline risk gate, audit & 4-pillar analysis (zero token required)
gitlytics analyze . --staged --bucket source_code --profile auto --json
gitlytics audit . --days 90 --json
```

### Option C: Gitlytics Cloud Automatic Nightly Sync
Connect repositories at `https://dashboard.gitlytics.dev` for automatic nightly archiving and instant MCP access via `repo_traffic`, `repo_intelligence`, `repo_health`, `repo_security`, `repo_guard`, and `workspace_triage`.
