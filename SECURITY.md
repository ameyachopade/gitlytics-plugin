# Security Policy - Gitlytics Agent Plugin & Skills

This repository is part of the **Gitlytics Ecosystem** and distributes the official Antigravity plugin, MCP configurations, and 4 Vercel Agent Skills (`npx skills add ameyachopade/gitlytics-plugin -g`).

## Supported Versions

| Version | Supported |
| :--- | :--- |
| `1.3.x` (latest) | Yes |
| `< 1.3.0` | No |

## Security Controls & Credential Safety

- **Zero-Auth Public Tools**: All 5 public tools (`widget_catalog`, `widget_embed`, `open_widget_studio`, `public_profile`, `package_telemetry`) on `https://api.gitlytics.dev/mcp` require zero credentials.
- **OAuth 2.1 + PKCE Primary Auth**: `mcp_config.json` connects directly to `https://api.gitlytics.dev/mcp-oauth` without embedded secrets; private workspace tools trigger standard OAuth 2.1 + PKCE browser sign-in in supported IDEs.
- **Per-Request MCP Security Policies**: Hosted `/mcp` and `/mcp-oauth` support `X-MCP-Readonly: true` (blocks write and live-refresh operations including `manage_portfolio` mutations and `refresh=true` sync/audit calls) and `X-MCP-Lockdown: true` (prompt-injection defense that redacts untrusted free-text prose such as bios, commit/PR bodies, release notes, and AI narratives while keeping measured structural metrics intact and setting `meta.lockdown_applied: true`).
- **Safe Local Rule Parsing**: Local `.gitlytics.yml` / `.gitlytics.yaml` risk-gate rules in `gitlytics v0.12.0+` are parsed using stdlib-only declarative parsing (no PyYAML, no `eval`, symlinked or out-of-repo files rejected).
- **No Hardcoded Secrets**: Never commit `glt_live_...` API keys, OAuth tokens, GitHub Personal Access Tokens (`ghp_...` / `github_pat_...`), or `.env` files. For headless CI/CD fallback or local stdio (`gitlytics mcp`), always pass `GITLYTICS_API_KEY` or `GITLYTICS_TOKEN` via process environment variables.
- **Instant Revocation**: If a `glt_live_...` API key or OAuth session is ever exposed, revoke it immediately at https://dashboard.gitlytics.dev/integrations.
- **Prompt & Tool Guardrails**: `rules/AGENTS.md` enforces catalog discovery before generating embeds, Pre-Edit Behavioral Risk Gate checks before touching high-churn files, and explicitly forbids asking users to paste raw GitHub PATs into chat.

## Reporting a Vulnerability

**Do not open a public GitHub issue for security vulnerabilities.**

Please report vulnerabilities privately using either:
1. GitHub's **Private Vulnerability Reporting** (**Security** tab -> **Advisories** -> **Report a vulnerability**).
2. Email **contact@gitlytics.dev** (or **ameyasanjaychopade@gmail.com**) with `[SECURITY]` in the subject line.

Please include:
- **Affected File or Skill** (e.g. `mcp_config.json`, `rules/AGENTS.md`, or a specific `skills/<name>/`)
- **Impact & Detailed Description**
- **Steps to Reproduce**

## Response SLA

1. **Acknowledgment**: Within 72 hours.
2. **Triage & Investigation**: Severity assessment and root-cause analysis.
3. **Fix & Advisory**: Coordinated patch release and credit (if desired).
