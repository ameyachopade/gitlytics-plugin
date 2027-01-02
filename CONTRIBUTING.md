# Contributing to Gitlytics Agent Plugin & Skills

Thank you for contributing to the **Gitlytics Ecosystem**. This repository distributes the official Antigravity plugin, MCP configurations (`https://api.gitlytics.dev/mcp-oauth`, `https://api.gitlytics.dev/mcp`, `https://api.gitlytics.dev/mcp/x/{toolset}`, and local stdio), 7 cohesive Vercel Agent Skills (`npx skills add ameyachopade/gitlytics-plugin -g`), and 3 delegate agents.

## Getting Started

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/ameyachopade/gitlytics-plugin.git
   cd gitlytics-plugin
   ```
2. Create a feature branch:
   ```bash
   git checkout -b feat/your-change
   ```

## Local Verification

Before opening a pull request, run the offline validator from the repository root:

```bash
python scripts/validate_plugin.py
```

This verifies:
- `plugin.json` conforms strictly to the Antigravity plugin schema and uses plain-English descriptions.
- All JSON files (`plugin.json`, `server.json`, `opencode.json`, `mcp_config.json`, `mcp_config.local.json`, `.mcp.json`, `.claude-plugin/*.json`, `.codex-plugin/plugin.json`, and `evals/evals.json`) are valid, version-aligned, and properly namespaced.
- `README.md` preserves its managed ecosystem badge block and documents all 12 canonical Cloud tools, 5 Cloud toolsets, and 11 uniform `local_*` tools.
- Every `skills/<name>/SKILL.md` has valid YAML frontmatter matching its directory name, stays under 500 lines, has valid relative `references/` links, and includes `evals/evals.json`.
- `rules/AGENTS.md` has no YAML frontmatter.
- Zero em dashes, en dashes, sparkle icons, disallowed repository references, stale CLI version pins, or unnoted legacy tool aliases appear in text files.

## Standards & Guardrails

- **Concise Skills**: Keep `SKILL.md` files concise and imperative (under 350 lines preferred) and move long examples or playbooks into `references/`.
- **Live Catalog Discovery**: Never invent or guess Gitlytics card slugs, theme IDs, variants, or tech logo slugs; always instruct agents to discover via `widgets(action="catalog", ...)` (including `section="logos"` + `queries=[...]`) and validate via `widgets(action="embed", ...)`.
- **Canonical Tool Names**: Always use the 12 canonical Cloud tools (`widgets`, `portfolio`, `gitlytics_docs`, `public_profile`, `package_telemetry`, `workspace_overview`, `repo_traffic`, `repo_intelligence`, `repo_health`, `repo_security`, `repo_guard`, `workspace_triage`) and 11 uniform local tools (`local_vault_summary`, `local_query_csv_vault`, `local_fetch_traffic`, `local_sync_archive`, `local_star_history`, `local_repo_analyze`, `local_gate_check`, `local_release_check`, `local_repo_audit`, `local_test_impact`, `local_widget_embed`).
- **Zero Secrets**: Never commit API keys, OAuth tokens, or GitHub PATs.
- **Security Issues**: Follow [SECURITY.md](SECURITY.md) and report vulnerabilities privately.

## Pull Request Checklist

- [ ] `python scripts/validate_plugin.py` prints `PASS`
- [ ] Any new or updated skill includes realistic test prompts in `evals/evals.json`
- [ ] No secrets or hardcoded tokens are staged

## The Gitlytics Ecosystem

| Project | Role | Link |
| :--- | :--- | :--- |
| [gitlytics](https://github.com/ameyachopade/gitlytics) | Core Python library, CLI (`v0.16.0+`, 26 commands including `init`, `vault`, `workspace`, `hook`, `test-impact`, `audit`, and `setup`), pure-Git analyzer, local stdio MCP & local dashboard | [PyPI](https://pypi.org/project/gitlytics) |
| [gitlytics-npm](https://github.com/ameyachopade/gitlytics-npm) | Zero-dependency Node.js CLI, JS/TS SDK, dual-mode MCP & local dashboard | [npm (`@gitlytics/cli`)](https://www.npmjs.com/package/@gitlytics/cli) |
| [gitlytics-plugin](https://github.com/ameyachopade/gitlytics-plugin) *(this repo)* | Official multi-host plugin, MCP config, 7 `npx skills`, and 3 delegate agents | [skills.sh](https://skills.sh/ameyachopade/gitlytics-plugin) |
| [gitlytics-github-traffic-automation](https://github.com/ameyachopade/gitlytics-github-traffic-automation) | Composite GitHub Action for automated CSV backups | [GitHub Action](https://github.com/ameyachopade/gitlytics-github-traffic-automation) |
| **Gitlytics Portfolio** | Verified recruiter portfolio across GitHub, 12 coding platforms & package telemetry | [portfolio.gitlytics.dev](https://portfolio.gitlytics.dev) |
| **Gitlytics Web & Docs** | Homepage, Docs Hub & Engineering Blog | [gitlytics.dev](https://gitlytics.dev) / [docs.gitlytics.dev](https://docs.gitlytics.dev) / [blog.gitlytics.dev](https://blog.gitlytics.dev) |
| **Gitlytics Cloud Dashboard & API** | Hosted Analytics Dashboard, Widget Studio, SVG Engine & MCP Server | [dashboard.gitlytics.dev](https://dashboard.gitlytics.dev) / [widgets.gitlytics.dev](https://widgets.gitlytics.dev) / [api.gitlytics.dev](https://api.gitlytics.dev) |
