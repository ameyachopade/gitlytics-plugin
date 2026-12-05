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

Connect **Antigravity**, **Claude Code**, **Cursor**, **Windsurf**, **Codex**, and **OpenCode** to Gitlytics' Git Intelligence platform: 10 canonical forge-agnostic MCP tools, 4 interactive MCP Apps (**Workspace**, **AI Health**, **Widget Studio**, **Portfolio Preview**), persistent repository telemetry, release impact, package conversion analytics, and 50-theme SVG/2x PNG README widgets.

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
* **Zero-Login Public Mode (4 public widget, batch badge, logo, profile & star-history tools immediately):** `https://api.gitlytics.dev/mcp`
* **Headless / CI Fallback:** `https://api.gitlytics.dev/mcp` with a scoped `glt_live_...` API key from [dashboard.gitlytics.dev/integrations](https://dashboard.gitlytics.dev/integrations).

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

### 3. Optional Local/Offline Stdio Mode (`gitlytics[mcp]`)

For privacy-first users querying local `traffic_*.csv` archives without touching Gitlytics Cloud:

```bash
pip install "gitlytics[mcp]"
export GITLYTICS_TOKEN="your_github_token_in_env"
gitlytics mcp --data-dir ./data
```

See [mcp_config.local.json](mcp_config.local.json) for the local stdio configuration template.

---

## Exposed MCP Tools (10 Canonical Forge-Agnostic Tools)

### Public Tools (No API Key Needed)

| Tool | Purpose |
| :--- | :--- |
| `widget_catalog` | Lists all 50 profile cards, 50 themes, 20 visual variants, shapes, and searches the 200 verified tech logo slugs (`logo_queries` supports up to 25 technologies in 1 call). |
| `widget_embed` | Validates parameters and generates single or batch (up to 30 `items`) SVG URLs, Markdown, HTML, and light/dark `<picture>` embeds with shared `defaults` and layout assembly. |
| `open_widget_studio` | Launches the interactive **Gitlytics Badge & Widget Studio** MCP App with live split light/dark preview and catalog search. |
| `public_profile` | Fetches cached public GitHub user stats, top repositories, and optional cumulative star history & milestone projection. |

### Authenticated Cloud Tools (OAuth 2.1 or `glt_live_...` Scoped API Key)

| Tool | Required Scope | Purpose |
| :--- | :--- | :--- |
| `workspace_overview` | `read:traffic` | Aggregates connected repos, traffic totals, anomaly signals, and optional cached AI health scores (`include_health=true`, requires `read:analysis`) across your workspace in 1 call. |
| `repo_traffic` | `read:traffic` (`write:refresh` to sync) | Queries archived views, unique visitors, clones, referrers, and top paths (up to 365 days; `daily`, `weekly`, or `summary`), or triggers an on-demand cooldown-bounded refresh (`refresh=true`). |
| `repo_intelligence` | `read:traffic` | Returns traffic anomalies, 7d pre/post release impact markers, and deterministic 8-check OSS launch readiness scores. |
| `repo_health` | `read:analysis` (`write:refresh` to run) | Reads diff-aware AI health scorecards (`score_history` + `progress_since_last`), key areas, and recommendations, or runs a fresh audit (`run=true`, 6h cooldown). |
| `package_telemetry` | `read:traffic` | Queries or links PyPI, npm, crates.io, and Docker Hub download telemetry for a repository alongside GitHub clone conversion metrics. |
| `manage_portfolio` | `read:traffic` (`write:portfolio` to edit/brief) | Reads, updates, views private visit analytics, or generates a Groq recruiter brief for your live portfolio at `portfolio.gitlytics.dev/<slug>`. |

### Interactive MCP Apps (SEP-1865)

Clients that support MCP Apps (`text/html;profile=mcp-app`, such as Antigravity) automatically render 4 interactive UI views while CLI and text-only agents continue receiving compact structured JSON:

| MCP App (`ui://` Resource) | Triggered By | Highlights |
| :--- | :--- | :--- |
| **Gitlytics Traffic Dashboard** (`ui://gitlytics/traffic-dashboard.html`) | `workspace_overview`, `repo_traffic` | Interactive Line/Bar charts with click-to-pin HUD, Views/Uniques/Clones/Avg toggles, clickable Referrers & Paths, Star History curve, AI Health sub-tab, and Side Pane + Full-Page Sidebar entrypoints. |
| **Gitlytics AI Health Scorecard** (`ui://gitlytics/health-scorecard.html`) | `repo_health` | Radial health gauge, score history sparkline, Resolved vs Still Open audit progression badges, expandable directory Key Areas, interactive Action Checklist, and live Traffic Snapshot tab. |
| **Gitlytics Badge & Widget Studio** (`ui://gitlytics/badge-studio.html`) | `widget_embed`, `open_widget_studio` | Dynamic catalog loading (50 themes, 20 variants, valid shapes), searchable warm popover dropdowns, Dual Light/Dark Split View, batch reordering, and live `+ Add Tech Badge` composer. |
| **Gitlytics Portfolio Preview** (`ui://gitlytics/portfolio-preview.html`) | `manage_portfolio` | Live preview of your `portfolio.gitlytics.dev` recruiter dossier: verified GitHub stars, 30d package downloads, 12 coding platforms, and Groq recruiter brief inside chat. |

All four apps implement SEP-1865 `inline`, `fullscreen`, and `pip` display mode negotiation automatically when advertised by the host.

### MCP Resources & Prompts

* **Resources:**
  * `gitlytics://catalog/widgets` - Complete JSON catalog of cards, variants, and shapes.
  * `gitlytics://catalog/themes` - Complete JSON catalog of all 50 unified themes.
  * `gitlytics://catalog/logos` - Complete JSON catalog of all verified technology SVG logos.
  * `gitlytics://catalog/logos/{category}` & `gitlytics://catalog/cards/{category}` - Category-filtered resource templates.
* **Prompts:** `create_badge_row`, `upgrade_readme`, `audit_repo_traffic`.

---

## Included Skills (4)

| Skill | Focus |
| :--- | :--- |
| [`gitlytics-widgets`](skills/gitlytics-widgets/SKILL.md) | GitHub profile README cards (50 cards), 50 unified themes, 20 visual variants, charts, and light/dark `<picture>` layouts. |
| [`gitlytics-badges`](skills/gitlytics-badges/SKILL.md) | Tech-stack logo capsules (200 verified icons), custom concept badges, live views/clones/stars badges, and PyPI version badges. |
| [`gitlytics-analytics`](skills/gitlytics-analytics/SKILL.md) | Traffic anomaly diagnostics, clone-to-visitor conversion analysis, star projections, and AI health scorecards. |
| [`gitlytics-automation`](skills/gitlytics-automation/SKILL.md) | Defeating GitHub's 14-day traffic limit via GitHub Actions, local `gitlytics sync` cron jobs, and safe self-hosted dashboards. |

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
| **[gitlytics](https://github.com/ameyachopade/gitlytics)** | Core Python library, CLI (`fetch`, `sync`, `doctor`, `report`, `analyze`, `stars`, `dashboard`, `mcp`), and self-hosted local dashboard | [PyPI](https://pypi.org/project/gitlytics/) |
| **[gitlytics-npm](https://github.com/ameyachopade/gitlytics-npm)** | Zero-dependency Node.js CLI, JS/TS SDK, dual-mode MCP & local dashboard | [npm (`@gitlytics/cli`)](https://www.npmjs.com/package/@gitlytics/cli) |
| **[gitlytics-plugin](https://github.com/ameyachopade/gitlytics-plugin)** *(this repo)* | Official Antigravity plugin, MCP configs & 4 Vercel Agent Skills | [skills.sh](https://skills.sh/ameyachopade/gitlytics-plugin) |
| **[gitlytics-github-traffic-automation](https://github.com/ameyachopade/gitlytics-github-traffic-automation)** | Composite GitHub Action for automated CSV traffic backups | [GitHub Action](https://github.com/ameyachopade/gitlytics-github-traffic-automation) |
| **Gitlytics Portfolio** | One-stop verified recruiter portfolio across GitHub, 12 coding/AI platforms, packages & Visual PDF export | [portfolio.gitlytics.dev](https://portfolio.gitlytics.dev) |
| **Gitlytics Web & Docs** | Official Homepage, Docs Hub & Engineering Blog | [gitlytics.dev](https://gitlytics.dev) / [docs.gitlytics.dev](https://docs.gitlytics.dev) / [blog.gitlytics.dev](https://blog.gitlytics.dev) |
| **Gitlytics Cloud Dashboard** | Hosted Analytics Dashboard, Embed Studio & MCP OAuth Consent UI | [dashboard.gitlytics.dev](https://dashboard.gitlytics.dev) |
| **Gitlytics Hosted API & MCP** | 50-card / 200-logo SVG engine & Streamable HTTP MCP server (`/mcp-oauth` & `/mcp`) | [api.gitlytics.dev](https://api.gitlytics.dev) |

---

## 🤝 Contributing, Security & License

- **Contributing**: See [`CONTRIBUTING.md`](CONTRIBUTING.md) for skill guidelines and validator checks.
- **Security**: See [`SECURITY.md`](SECURITY.md) for credential safety and private vulnerability reporting.
- **License**: Licensed under the [Apache License 2.0](LICENSE).
