# Security Policy - Gitlytics Agent Plugin & Skills

This repository is part of the **Gitlytics Ecosystem** and distributes the official multi-host plugin, MCP configurations, 7 cohesive Vercel Agent Skills (`npx skills add ameyachopade/gitlytics-plugin -g`), and 3 delegate agents.

## Supported Versions

| Version | Supported |
| :--- | :--- |
| `2.0.x` (latest) | Yes |
| `< 2.0.0` | No |

## Security Controls & Credential Safety

- **Zero-Auth Public Tools**: All 4 canonical public tools (`widgets`, `gitlytics_docs`, `public_profile`, `package_telemetry`) on `https://api.gitlytics.dev/mcp` require zero credentials.
- **OAuth 2.1 Primary Auth**: `mcp_config.json` connects directly to `https://api.gitlytics.dev/mcp-oauth` without embedded secrets; private workspace tools trigger standard OAuth 2.1 browser sign-in in supported IDEs.
- **Granular Least-Privilege Scopes**: Authenticated Cloud tools enforce narrow read/write scopes (`read:traffic`, `read:analysis`, `write:refresh`, `write:portfolio`, `read:security`/`write:security`, `read:guard`/`write:guard`, `read:triage`/`write:triage`) and support composable toolsets (`core`, `security`, `triage`, `showcase`, `docs`) via `X-MCP-Toolsets` or `/mcp/x/{toolset}`.
- **Per-Request MCP Security Policies**: Hosted `/mcp` and `/mcp-oauth` support `X-MCP-Readonly: true` (blocks write and live-refresh operations across `portfolio`, `repo_traffic`, `repo_health`, `repo_security`, `repo_guard`, and `workspace_triage`) and `X-MCP-Lockdown: true` (prompt-injection defense that redacts untrusted free-text prose such as bios, commit/PR bodies, release notes, and AI narratives while keeping measured structural metrics intact and setting `meta.lockdown_applied: true`).
- **Local Stdio Hardening (`gitlytics v0.14.0+`)**: Local `gitlytics mcp` supports `--readonly`, `--lockdown`, `--toolsets` (`vault`, `git`, `widgets`), and `--exclude-tools` to restrict tool access and redact untrusted Git/CSV text without touching the network.
- **Safe Local Rule Parsing**: Local `.gitlytics.yml` / `.gitlytics.yaml` risk-gate rules in `gitlytics v0.14.0+` are parsed using stdlib-only declarative parsing (no PyYAML, no `eval`, symlinked or out-of-repo files rejected).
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
