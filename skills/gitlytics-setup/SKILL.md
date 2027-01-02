---
name: gitlytics-setup
description: >-
  Set up and verify Gitlytics Cloud MCP, local stdio MCP, and Python/Node CLIs
  (`gitlytics doctor`, toolsets, read-only/lockdown mode). Trigger for Gitlytics
  setup, MCP connection checks, or auth troubleshooting.
user-invocable: true
---

# Gitlytics Setup & Readiness Skill

Get Gitlytics connected cleanly in Antigravity, Claude Code, Grok Build, Codex, OpenCode, or local stdio mode without exposing credentials or bloating agent context.

## Platform facts

- Python CLI `gitlytics` 0.16.0 ships 26 commands: `gate`, `fetch`, `sync`, `dashboard`, `stars`, `doctor`, `report`, `analyze`, `audit`, `hook`, `test-impact`, `mcp`, `release-check`, `coverage`, `setup`, `init`, `context`, `explain-risk`, `changes`, `hotspots`, `ownership`, `coupling`, `compare`, `summary`, `workspace`, and `vault`.
- The plugin ships 7 Agent Skills: `gitlytics-setup`, `gitlytics-security`, `gitlytics-guard`, `gitlytics-triage`, `gitlytics-analytics`, `gitlytics-automation`, and `gitlytics-showcase`.
- Hosted MCP exposes 1 unified Gitlytics MCP App with 4 views: Workspace & Triage, Guard & Security, Portfolio Preview, and Widget Studio.
- Python local MCP exposes 11 `local_*` tools (`local_vault_summary`, `local_query_csv_vault`, `local_fetch_traffic`, `local_sync_archive`, `local_star_history`, `local_repo_analyze`, `local_gate_check`, `local_release_check`, `local_repo_audit`, `local_test_impact`, `local_widget_embed`). Node local MCP exposes 10 `local_*` tools.
- Hosted workspace capabilities start on by default. Workspace admins can disable a module with an explicit override.

## Security Rules

1. **Never ask for raw GitHub PATs or API keys in chat.**
   - **Public Cloud MCP (`https://api.gitlytics.dev/mcp`):** Zero login needed for `widgets`, `gitlytics_docs`, `public_profile`, and `package_telemetry`.
   - **Private Cloud MCP (`https://api.gitlytics.dev/mcp-oauth`):** Use OAuth 2.1 browser sign-in in supported hosts (primary). For headless/CI setups, direct users to mint a scoped `glt_live_...` API key at `https://dashboard.gitlytics.dev/integrations` and pass it via environment variable (`Authorization: Bearer ${GITLYTICS_API_KEY}`).
   - **Local Stdio MCP (`gitlytics mcp` or `npx -y @gitlytics/cli mcp --mode local`):** Separate from Cloud MCP auth. Export `GITLYTICS_TOKEN` in the process environment only when live GitHub sync is needed; pure-Git tools (`local_repo_analyze`, `local_gate_check`, `local_release_check`, `local_repo_audit`, `local_test_impact`) require zero token and zero network.

## Workflow

### Step 1: Check Cloud Connection
Call `workspace_overview(action="connection_status")` to verify authentication, active scopes, and connected repositories.
- If `401` / `auth_required`: confirm public tools work immediately and guide the user to sign in via OAuth 2.1 (or switch to `https://api.gitlytics.dev/mcp` for zero-login public mode).
- If looking up CLI/MCP/config documentation without logging in, call `gitlytics_docs(query=...)`.

### Step 2: Check Local CLI Readiness & Auto-Configure Agents (Optional)
For local CSV vaults, offline pure-Git risk gates, or automatic MCP config writing across Antigravity, Claude Code, Codex, Cursor, and OpenCode:
```bash
npx -y @gitlytics/cli setup     # zero-install (or: pipx run gitlytics setup / uvx gitlytics setup)
pip install "gitlytics>=0.16.0" # or: npm install -g @gitlytics/cli
gitlytics setup                 # interactive agent picker (supports --yes, --target, --toolset, --dry-run, --print-config, --uninstall)
gitlytics doctor
```
Add `[dataframe]` (`pip install "gitlytics[dataframe]>=0.16.0"`) only if pandas/numpy dataframe helpers are needed. `[terminal]` (`pip install "gitlytics[terminal]>=0.16.0"`) is a zero-extra plain terminal view marker (no Textual).
- `gitlytics init` preview exits `2`, `--dry-run` exits `0`, and `--apply` prints a first-run summary.
- `import gitlytics` exposes typed lazy SDK exports for fast startup; set `GITLYTICS_GIT_CACHE=0` to disable the bounded HEAD/index-pure git cache.

### Step 3: Recommend Lean Toolsets & Hardening
Match the endpoint or flags to the task so context stays small:
- **Cloud composable toolsets (`/mcp/x/{toolset}` or `X-MCP-Toolsets`):**
  - `core` (`workspace_overview`, `repo_traffic`, `repo_intelligence`, `repo_health`)
  - `security` (`repo_security`, `repo_guard`)
  - `triage` (`workspace_triage`)
  - `showcase` (`widgets`, `portfolio`, `public_profile`, `package_telemetry`)
  - `docs` (`gitlytics_docs`)
- **Cloud hardening headers:** `X-MCP-Readonly: true` (read-only audits), `X-MCP-Lockdown: true` (untrusted external PRs/repos), `X-MCP-Exclude-Tools` (hide specific tools).
- **Local toolsets (`gitlytics mcp`):** `--toolsets vault,git,widgets`, `--readonly`, `--lockdown`, `--exclude-tools`.
