---
name: gitlytics-setup
description: >-
  Set up and verify Gitlytics across Cloud MCP, local stdio MCP, and the
  Python/Node CLIs. Check Cloud OAuth 2.1 / API key connection status, local
  CLI readiness (`gitlytics doctor`), composable Cloud toolsets
  (`/mcp/x/{toolset}`), local `--toolsets`, and read-only/lockdown hardening.
  Trigger whenever the user asks to set up Gitlytics, connect MCP, check their
  Gitlytics connection or org, pick a toolset, or troubleshoot auth errors.
user-invocable: true
---

# Gitlytics Setup & Readiness Skill

Get Gitlytics connected cleanly in Antigravity, Claude Code, Grok Build, Codex, OpenCode, or local stdio mode without exposing credentials or bloating agent context.

## Security Rules

1. **Never ask for raw GitHub PATs or API keys in chat.**
   - **Public Cloud MCP (`https://api.gitlytics.dev/mcp`):** Zero login needed for `widgets`, `gitlytics_docs`, `public_profile`, and `package_telemetry`.
   - **Private Cloud MCP (`https://api.gitlytics.dev/mcp-oauth`):** Use OAuth 2.1 browser sign-in in supported hosts (primary). For headless/CI setups, direct users to mint a scoped `glt_live_...` API key at `https://dashboard.gitlytics.dev/integrations` and pass it via environment variable (`Authorization: Bearer ${GITLYTICS_API_KEY}`).
   - **Local Stdio MCP (`gitlytics mcp` or `npx -y @gitlytics/cli mcp --mode local`):** Separate from Cloud MCP auth. Export `GITLYTICS_TOKEN` in the process environment only when live GitHub sync is needed; pure-Git tools (`local_repo_analyze`, `local_gate_check`, `local_release_check`, `local_repo_audit`) require zero token and zero network.

## Workflow

### Step 1: Check Cloud Connection
Call `workspace_overview(action="connection_status")` to verify authentication, active scopes, and connected repositories.
- If `401` / `auth_required`: confirm public tools work immediately and guide the user to sign in via OAuth 2.1 (or switch to `https://api.gitlytics.dev/mcp` for zero-login public mode).
- If looking up CLI/MCP/config documentation without logging in, call `gitlytics_docs(query=...)`.

### Step 2: Check Local CLI Readiness & Auto-Configure Agents (Optional)
For local CSV vaults, offline pure-Git risk gates, or automatic MCP config writing across Antigravity, Claude Code, Codex, Cursor, and OpenCode:
```bash
npx -y @gitlytics/cli setup     # zero-install (or: pipx run gitlytics setup / uvx gitlytics setup)
pip install "gitlytics>=0.14.0" # or: npm install -g @gitlytics/cli
gitlytics setup                 # interactive agent picker (supports --yes, --target, --toolset, --dry-run, --print-config, --uninstall)
gitlytics doctor
```
Add `[dataframe]` (`pip install "gitlytics[dataframe]>=0.14.0"`) only if pandas/numpy dataframe helpers are needed.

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
