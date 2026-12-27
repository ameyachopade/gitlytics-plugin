# Gitlytics Plugin Guardrails

- Require explicit user confirmation before any mutating MCP action (`create_fix_pr`, `update_finding`, `trigger_scan`, `cancel_scan`, `post_suggestion`, `bulk_mark_triaged`, `assign_reviewer`, `assign_issue`, `update_issue_labels`, `set_priority`, `portfolio(action="update"|"generate_brief")`).
- Never ask users to paste raw GitHub PATs in chat or pass tokens as MCP arguments; use OAuth 2.1, scoped `glt_live_...` keys, or `GITLYTICS_TOKEN` env vars.
- Discover widget IDs, themes, variants, and logo slugs via `widgets(action="catalog")` and generate embeds via `widgets(action="embed")`; never guess slugs.
- Default to `response_format="concise"` and load the matching `gitlytics-*` skill for detailed tool, CLI, or workflow guidance.
- Distinguish `Measured` metrics from `AI Synthesis` when reporting `repo_health`. Use regular hyphens (`-`), never em/en dashes.
