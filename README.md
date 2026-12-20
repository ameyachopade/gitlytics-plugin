<div align="center">

<img src="https://raw.githubusercontent.com/ameyachopade/gitlytics/main/assets/logo.png" alt="Gitlytics Logo" width="140" />

# Gitlytics Agent Plugin & Skills

### Official MCP Server Config, Agent Skills (`npx skills`), and Antigravity Plugin for Gitlytics

<!-- GITLYTICS:ECOSYSTEM_BADGES:START -->
[![PyPI](https://api.gitlytics.dev/api/badge/pypi/gitlytics.svg?label=PyPI&color=E25A1C&theme=gitlytics-dark&variant=clay)](https://pypi.org/project/gitlytics/)
[![npm](https://api.gitlytics.dev/api/badge/npm/@gitlytics/cli.svg?label=npm&color=E25A1C&theme=gitlytics-dark&variant=clay)](https://www.npmjs.com/package/@gitlytics/cli)
[![License](https://api.gitlytics.dev/api/badge/static.svg?label=License&message=Apache+2.0&color=334155&theme=gitlytics-dark&variant=clay)](LICENSE)
[![Agent Skills](https://api.gitlytics.dev/api/badge/skills/ameyachopade/gitlytics-plugin.svg?label=skills.sh&color=334155&theme=gitlytics-dark&variant=clay)](https://skills.sh/ameyachopade/gitlytics-plugin)
[![MCP](https://api.gitlytics.dev/api/badge/static.svg?label=MCP&message=OAuth+2.1&color=E25A1C&theme=gitlytics-dark&variant=clay)](https://docs.gitlytics.dev/mcp)

<br/>

[![Home](https://api.gitlytics.dev/api/badge/static.svg?label=Site&message=gitlytics.dev&color=334155&theme=gitlytics-dark&variant=clay)](https://gitlytics.dev)
[![Dashboard](https://api.gitlytics.dev/api/badge/static.svg?label=App&message=dashboard.gitlytics.dev&color=334155&theme=gitlytics-dark&variant=clay)](https://dashboard.gitlytics.dev)
[![Portfolio](https://api.gitlytics.dev/api/badge/static.svg?label=Portfolio&message=portfolio.gitlytics.dev&color=334155&theme=gitlytics-dark&variant=clay)](https://portfolio.gitlytics.dev)
[![Widgets](https://api.gitlytics.dev/api/badge/static.svg?label=Widgets&message=widgets.gitlytics.dev&color=334155&theme=gitlytics-dark&variant=clay)](https://widgets.gitlytics.dev)
[![Docs](https://api.gitlytics.dev/api/badge/static.svg?label=Docs&message=docs.gitlytics.dev&color=334155&theme=gitlytics-dark&variant=clay)](https://docs.gitlytics.dev)
[![Blog](https://api.gitlytics.dev/api/badge/static.svg?label=Blog&message=blog.gitlytics.dev&color=334155&theme=gitlytics-dark&variant=clay)](https://blog.gitlytics.dev)
<!-- GITLYTICS:ECOSYSTEM_BADGES:END -->

<br/>

Connect **Antigravity**, **Claude Code**, **Cursor**, **Windsurf**, **Codex**, and **OpenCode** to Gitlytics' Git Intelligence platform: **Code Guard** Fix Packets & PR review workflows, **Security Deep Scan & Delta Scan** (91-CWE SAST + OSV.dev/Dependabot), **Triage Inbox** & Cloud AST analytics, 10 canonical forge-agnostic MCP tools (MCP 2025/2026 `outputSchema`, concise defaults, Pre-Edit Behavioral Risk Gate, 4-pillar health scorecard), 4 interactive MCP Apps (**Workspace**, **AI Health**, **Widget Studio**, **Portfolio Preview**), persistent repository telemetry, package conversion analytics, and 50-theme SVG/2x PNG README widgets.

</div>

---

## Quick Start

### 1. Install Agent Skills via Vercel CLI (`skills.sh`)

Works across Claude Code, Cursor, Codex, OpenCode, and Antigravity:

```bash
npx skills add ameyachopade/gitlytics-plugin -g
```

Install an individual skill:

```bash
npx skills add ameyachopade/gitlytics-plugin@gitlytics-widgets -g
npx skills add ameyachopade/gitlytics-plugin@gitlytics-badges -g
npx skills add ameyachopade/gitlytics-plugin@gitlytics-analytics -g
npx skills add ameyachopade/gitlytics-plugin@gitlytics-automation -g
```

### 2. Connect the Hosted Cloud MCP Server (Zero Python / Zero Key Required)

Choose the endpoint that matches your workflow:
* **1-Click OAuth 2.1 Sign-In (All 10 canonical tools - public + private workspace + portfolio):** `https://api.gitlytics.dev/mcp-oauth`
* **Zero-Login Public Mode (5 public widget, batch badge, logo, profile, star-history & package telemetry tools immediately):** `https://api.gitlytics.dev/mcp`
* **Headless / CI Fallback:** `https://api.gitlytics.dev/mcp` with a scoped `glt_live_...` API key from [dashboard.gitlytics.dev/integrations](https://dashboard.gitlytics.dev/integrations).
* **Optional Per-Request Security Headers:** Send `X-MCP-Readonly: true` to block writes/refreshes, and/or `X-MCP-Lockdown: true` to redact untrusted free-text prose (prompt-injection defense) while preserving measured metrics.

**Antigravity / Cursor / Windsurf / VS Code / OpenCode (`mcp_config.json` / `mcp.json` - 1-Click OAuth 2.1 Sign-In):**
```json
{
  "mcpServers": {
    "gitlytics": {
      "type": "http",
      "url": "https://api.gitlytics.dev/mcp-oauth"
    }
  }
}
```

**Public Widgets & Badges Only (Zero Login Required):**
```json
{
  "mcpServers": {
    "gitlytics": {
      "type": "http",
      "url": "https://api.gitlytics.dev/mcp"
    }
  }
}
```

**CLI Agents (Claude Code / Codex):**
```bash
# Claude Code - 1-click OAuth 2.1 sign-in (all 10 canonical tools)
claude mcp add --transport http gitlytics https://api.gitlytics.dev/mcp-oauth

# Claude Code - zero-login public tools only
claude mcp add --transport http gitlytics https://api.gitlytics.dev/mcp

# Codex - 1-click OAuth 2.1 sign-in
codex mcp add gitlytics --url https://api.gitlytics.dev/mcp-oauth
```

**Headless / CI API Key Fallback:**
Pass `Authorization: Bearer ${GITLYTICS_API_KEY}` in your client's `headers` on `https://api.gitlytics.dev/mcp` (or `--header "Authorization: Bearer ${GITLYTICS_API_KEY}"` in Claude Code).

### 3. Optional Local/Offline Stdio Mode (`gitlytics v0.12.0+`)

For privacy-first users querying local `traffic_*.csv` archives or running pure-Git pre-edit risk gates without touching Gitlytics Cloud:

```bash
pip install "gitlytics>=0.12.0"
export GITLYTICS_TOKEN="your_github_token_in_env"

# Local stdio MCP server (zero extra MCP dependencies; exposes local_vault_summary,
# local_query_csv_vault, local_fetch_traffic, local_sync_archive, local_star_history,
# local_build_widget_embed, local_build_widget_batch, and analyze_local_repo / local_analyze_repo)
gitlytics mcp --data-dir ./data

# Pure-Git offline behavioral risk gate & 4-pillar health analysis (zero token required)
gitlytics analyze . --files src/auth.py src/router.py --bucket source_code --profile auto --json
gitlytics analyze . --staged --json
```

Local analysis automatically loads declarative repository rules from `.gitlytics.yml` (or `.gitlytics.yaml`). See [mcp_config.local.json](mcp_config.local.json) for the local stdio configuration template.

---

## Exposed MCP Tools (10 Canonical Forge-Agnostic Tools)

All 10 hosted tools (Streamable HTTP MCP `2025-06-18` / `2025-03-26`, server `v2.0.0`) define strict `inputSchema` + `outputSchema`, return compact `structuredContent` with a uniform top-level `meta` envelope, default to `response_format="concise"` (pass `"detailed"` for full records), and support opaque `limit`/`cursor` pagination on list-returning endpoints.

### Public Tools (No API Key Needed)

| Tool | Purpose |
| :--- | :--- |
| `widget_catalog` | Lists all 50 profile cards, 50 themes, 50 visual variants, shapes, and searches the 200 verified tech logo slugs (`section="logos"` + `query` or `queries=[...]` up to 25 technologies in 1 call; supports `sections`, `compact`, `limit`/`cursor`, `response_format`). |
| `widget_embed` | Validates parameters and generates single or batch (up to 30 `items`) SVG URLs, Markdown, HTML, and light/dark `<picture>` embeds with shared `defaults`, `layout`, `on_error`, and `include_items`. |
| `open_widget_studio` | Launches the interactive **Gitlytics Widget Studio** MCP App (`theme`, `variant`) with live split light/dark preview, 2x PNG export, and catalog search. |
| `public_profile` | Fetches cached public GitHub user stats (`username`), top repositories, and optional cumulative star history & milestone projection (`owner`, `repo`, `include_star_history`, `limit`, `response_format`). |
| `package_telemetry` | Fetches Valkey-cached download counts (`downloads_last_day`/`week`/`month`) and latest version metadata for `ecosystem` (`pypi`, `npm`, `crates`, `docker`) and `package` (`response_format`). |

### Authenticated Cloud Tools (OAuth 2.1 or `glt_live_...` Scoped API Key)

| Tool | Required Scope | Purpose |
| :--- | :--- | :--- |
| `workspace_overview` | `read:traffic` | Aggregates connected repos, traffic totals, and anomaly signals (`include=["repos", "summary", "anomalies"]`), optional GitHub organization filter (`org` for Org Command Center rollups), and optional cached AI health scores (`include_health=true`, requires `read:analysis`), with `response_format` and `limit`/`cursor` pagination. |
| `repo_traffic` | `read:traffic` (`write:refresh` to sync) | Queries archived views, unique visitors, clones, referrers, and top paths (up to 365 days; `daily`, `weekly`, or `summary`; `response_format` + `limit`/`cursor`), or triggers an on-demand cooldown-bounded refresh (`refresh=true`, 5m cooldown). |
| `repo_intelligence` | `read:traffic` (`read:analysis` enriches findings) | Runs the **Pre-Edit Behavioral Risk Gate** (`files=[...]` 1..50 paths or `pr_number`, plus `bucket_filter="source_code"|"tests"|"docs"|"config_manifest"|"generated_vendor"|"all"` returning `risk_level`, `file_profiles`, `missing_cochange_files`, `matched_rules`, `suggested_reviewers`, `head_ci_status`, AST cyclic dependency & God Module signals, `guardrail_checks`), **DORA delivery metrics** (`include_dora=true`), **PR review triage & CODEOWNERS drift** (`include_pr_triage=true`), **Security/SBOM posture** (`include_security=true`), **CI Observability** (`failed_step`), **CHAOSS community health**, **Issue Context Pack** (`issue_number`), **period-over-period comparison** (`compare_periods=true`), traffic anomalies, 7d pre/post release impact (`include_releases`, `release_tag`), 8-check OSS readiness (`include_readiness`), and linked package telemetry (`include_packages`), with `response_format` and `limit`/`cursor`. |
| `repo_health` | `read:analysis` (`write:refresh` to run) | Reads the unified **4-pillar health scorecard** (`health_score_breakdown` tailored to `solo_oss` or `team` profile modes), explicit **Measured vs AI Synthesis provenance** (`provenance.metrics="measured"`, `provenance.narrative="ai_synthesis"|"stale_ai_synthesis"|"deterministic_fallback"`), `working_agreements`, `deterministic_recommendations`, `engineering_findings`, `score_history`, and `progress_since_last` (`include_history`, `response_format`, `limit`/`cursor`), or runs a fresh audit (`refresh=true`, 6h cooldown). |
| `manage_portfolio` | `read:traffic` or `read:analysis` (`write:portfolio` to edit/brief) | Reads (`action="get"`), updates (`action="update"`), views private visit analytics, or generates an AI recruiter brief (`action="generate_brief"`) for your live portfolio at `portfolio.gitlytics.dev/<slug>` (`response_format`). |

### Request Security Policies & App-Only UI Helpers

* **Read-Only Guard (`X-MCP-Readonly: true`):** Blocks all mutating or live-refresh MCP calls (`manage_portfolio(action="update"|"generate_brief")`, `repo_traffic(refresh=true)`, `repo_health(refresh=true)`) with `code="readonly_mode"`.
* **Prompt-Injection Lockdown (`X-MCP-Lockdown: true`):** Redacts untrusted free-text prose fields (bios, commit/PR bodies, release notes, AI narratives) with `[redacted by X-MCP-Lockdown]` while preserving measured structural metrics and setting `meta.lockdown_applied: true`.
* **Hidden App-Only UI Helpers (`visibility: ["app"]`):** `app_switch_window` and `app_filter_findings` are omitted from standard LLM `tools/list` (zero LLM context overhead) while callable directly by interactive MCP Apps via `tools/call` for instant time-window switching and finding filters.

### Interactive MCP Apps (SEP-1865)

Clients that support MCP Apps (`text/html;profile=mcp-app`, such as Antigravity) automatically render 4 interactive UI views while CLI and text-only agents continue receiving compact structured JSON:

| MCP App (`ui://` Resource) | Triggered By | Highlights |
| :--- | :--- | :--- |
| **Gitlytics Workspace** (`ui://gitlytics/workspace.html`; legacy alias `ui://gitlytics/traffic-dashboard.html`) | `workspace_overview`, `repo_traffic` | Interactive Line/Bar charts with click-to-pin HUD, Views/Uniques/Clones/Avg toggles, clickable Referrers & Paths, Star History curve, AI Health sub-tab, and instant `app_switch_window` time-window switching. |
| **Gitlytics AI Health** (`ui://gitlytics/health-scorecard.html`) | `repo_health` | Radial 4-pillar health gauge (`solo_oss`/`team`), Measured vs AI Synthesis provenance badges, working agreements, score history sparkline, Resolved vs Still Open progression, and instant `app_filter_findings` filtering. |
| **Gitlytics Widget Studio** (`ui://gitlytics/badge-studio.html`) | `widget_embed`, `open_widget_studio` | Dynamic catalog loading (50 themes, 50 variants, valid shapes), searchable warm popover dropdowns, Dual Light/Dark Split View, 2x PNG export, batch reordering, and live `+ Add Tech Badge` composer. |
| **Gitlytics Portfolio Preview** (`ui://gitlytics/portfolio-preview.html`) | `manage_portfolio` | Live preview of your `portfolio.gitlytics.dev` recruiter dossier: verified GitHub stars, 30d package downloads, 12 coding platforms, and AI recruiter brief inside chat. |

All four apps implement SEP-1865 `inline`, `fullscreen`, and `pip` display mode negotiation automatically when advertised by the host.

### MCP Resources & Prompts

* **Catalog Resources:**
  * `gitlytics://catalog/widgets` - Complete JSON catalog of cards, variants, and shapes.
  * `gitlytics://catalog/themes` - Complete JSON catalog of all 50 unified themes.
  * `gitlytics://catalog/logos` - Complete JSON catalog of all verified technology SVG logos.
  * `gitlytics://catalog/logos/{category}` & `gitlytics://catalog/cards/{category}` - Category-filtered resource templates.
* **Authenticated Repository Resource Templates (3):**
  * `gitlytics://repo/{owner}/{repo}/issue/{number}/context-pack` - Deterministic, token-budgeted JSON context pack for a GitHub issue (fenced prose, AST blast radius, temporal coupling, matching rules, recent PRs, CI flakes).
  * `gitlytics://repo/{owner}/{repo}/architecture.mmd` - Deterministic Mermaid `flowchart LR` diagram of repository/monorepo modules and highlighted import cycles.
  * `gitlytics://repo/{owner}/{repo}/agent-readiness` - Deterministic 0-100 AI-agent readiness audit (`AGENTS.md`, Copilot/Claude instructions, setup workflows, `.gitlytics.yml`, `llms.txt`, cycle/CI hygiene).
* **Prompts:**
  * **4 `gitlytics:*` Workflow Prompts:** `gitlytics:issue-context-pack`, `gitlytics:pr-risk-brief`, `gitlytics:release-readiness`, `gitlytics:diagnose-ci`.
  * **Catalog & README Prompts:** `create_badge_row`, `upgrade_readme`, `audit_repo_traffic`.

---

## Included Skills (4)

| Skill | Focus |
| :--- | :--- |
| [`gitlytics-widgets`](skills/gitlytics-widgets/SKILL.md) | GitHub profile README cards (50 cards), 50 unified themes, 50 visual variants, `used_by.svg` & `openssf.svg` badges, charts, and light/dark `<picture>` layouts. |
| [`gitlytics-badges`](skills/gitlytics-badges/SKILL.md) | Tech-stack logo capsules (200 verified icons), custom concept badges, live views/clones/stars/`used_by.svg`/`openssf.svg` badges, and PyPI/npm version badges. |
| [`gitlytics-analytics`](skills/gitlytics-analytics/SKILL.md) | Traffic anomaly diagnostics, Pre-Edit Behavioral Risk Gate, AST cyclic dependency & God Module checks, DORA metrics, PR triage, CI Observability, CHAOSS Community Health, Security/SBOM, Org Command Center, 4 `gitlytics:*` MCP prompts, 3 repo resource templates, and 4-pillar AI health scorecards. |
| [`gitlytics-automation`](skills/gitlytics-automation/SKILL.md) | Automated repository telemetry vaults via GitHub Actions, reusable `gitlytics-gate` PR Risk Gate Action, `.pre-commit-hooks.yaml`, `gitlytics gate` / `release-check` / OIDC `coverage upload`, `.gitlytics.yml` (`deny_new_cycles`, `forbidden_imports`), Signed Outbound Webhooks (`X-Gitlytics-Signature-256`), and safe self-hosted dashboards. |

---

## Repository Structure

```text
gitlytics-plugin/
├── plugin.json                  # Antigravity plugin manifest
├── mcp_config.json              # Hosted Streamable HTTP MCP config
├── mcp_config.local.json        # Optional local stdio MCP template
├── rules/AGENTS.md              # Always-on agent guardrails
├── assets/logo.png              # Plugin icon
├── skills/
│   ├── gitlytics-widgets/       # SKILL.md + references + evals
│   ├── gitlytics-badges/        # SKILL.md + references + evals
│   ├── gitlytics-analytics/     # SKILL.md + references + evals
│   └── gitlytics-automation/    # SKILL.md + references + evals
├── scripts/validate_plugin.py   # Offline schema & lint validator
├── SECURITY.md
├── CONTRIBUTING.md
└── LICENSE
```

## Validation

```bash
python scripts/validate_plugin.py
```

---

## 🔗 The Gitlytics Ecosystem

| Project | Role | Link |
| :--- | :--- | :--- |
| **[gitlytics](https://github.com/ameyachopade/gitlytics)** | Core Python library, CLI (`fetch`, `sync`, `doctor`, `report`, `analyze`, `gate`, `release-check`, `coverage`, `stars`, `dashboard`, `mcp`), reusable `gitlytics-gate` Action, `.pre-commit-hooks.yaml`, and self-hosted local dashboard | [PyPI](https://pypi.org/project/gitlytics/) |
| **[gitlytics-npm](https://github.com/ameyachopade/gitlytics-npm)** | Zero-dependency Node.js CLI, JS/TS SDK, dual-mode MCP & local dashboard | [npm (`@gitlytics/cli`)](https://www.npmjs.com/package/@gitlytics/cli) |
| **[gitlytics-plugin](https://github.com/ameyachopade/gitlytics-plugin)** *(this repo)* | Official Antigravity plugin, MCP configs & 4 Vercel Agent Skills | [skills.sh](https://skills.sh/ameyachopade/gitlytics-plugin) |
| **[gitlytics-github-traffic-automation](https://github.com/ameyachopade/gitlytics-github-traffic-automation)** | Composite GitHub Action for automated CSV traffic backups | [GitHub Action](https://github.com/ameyachopade/gitlytics-github-traffic-automation) |
| **Gitlytics Portfolio** | One-stop verified recruiter portfolio across GitHub, 12 coding/AI platforms, packages & Visual PDF export | [portfolio.gitlytics.dev](https://portfolio.gitlytics.dev) |
| **Gitlytics Web & Docs** | Official Homepage, Docs Hub & Engineering Blog | [gitlytics.dev](https://gitlytics.dev) / [docs.gitlytics.dev](https://docs.gitlytics.dev) / [blog.gitlytics.dev](https://blog.gitlytics.dev) |
| **Gitlytics Cloud Dashboard** | Hosted Analytics Dashboard, Org Command Center, 30 Curated OSS Collections, Discord / Email / Signed Outbound Webhooks, Embed Studio & MCP OAuth Consent UI | [dashboard.gitlytics.dev](https://dashboard.gitlytics.dev) |
| **Gitlytics Hosted API & MCP** | 50-card / 200-logo SVG engine, `used_by.svg` & `openssf.svg` badges, & Streamable HTTP MCP server (`/mcp-oauth` & `/mcp`) | [api.gitlytics.dev](https://api.gitlytics.dev) |

---

## 🤝 Contributing, Security & License

- **Contributing**: See [`CONTRIBUTING.md`](CONTRIBUTING.md) for skill guidelines and validator checks.
- **Security**: See [`SECURITY.md`](SECURITY.md) for credential safety and private vulnerability reporting.
- **License**: Licensed under the [Apache License 2.0](LICENSE).
