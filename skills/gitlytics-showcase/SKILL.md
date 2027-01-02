---
name: gitlytics-showcase
description: >-
  Build and validate GitHub README profile cards, SVG/2x PNG badges, tech logos,
  Widget Studio previews, and Developer Portfolios. Trigger for README upgrades,
  badges, themes, or portfolio management.
user-invocable: true
---

# Gitlytics Showcase Skill (Widgets, Badges & Portfolio)

Create cohesive, server-validated README visuals (`https://api.gitlytics.dev`) and manage live Developer Portfolios (`https://portfolio.gitlytics.dev`) across `widgets`, `portfolio`, and `public_profile`.

## Platform facts

- Python CLI `gitlytics` 0.16.0 ships 26 commands: `gate`, `fetch`, `sync`, `dashboard`, `stars`, `doctor`, `report`, `analyze`, `audit`, `hook`, `test-impact`, `mcp`, `release-check`, `coverage`, `setup`, `init`, `context`, `explain-risk`, `changes`, `hotspots`, `ownership`, `coupling`, `compare`, `summary`, `workspace`, and `vault`.
- The plugin ships 7 Agent Skills: `gitlytics-setup`, `gitlytics-security`, `gitlytics-guard`, `gitlytics-triage`, `gitlytics-analytics`, `gitlytics-automation`, and `gitlytics-showcase`.
- Hosted MCP exposes 1 unified Gitlytics MCP App with 4 views: Workspace & Triage, Guard & Security, Portfolio Preview, and Widget Studio.
- Python local MCP exposes 11 `local_*` tools. Node local MCP exposes 10 `local_*` tools.
- Hosted workspace capabilities start on by default. Workspace admins can disable a module with an explicit override.

## Non-Negotiable Rules

1. **Discover before choosing.** Always call `widgets(action="catalog", ...)` (`sections=["cards","themes","variants","shapes"], compact=True` or `section="logos", queries=[...]` up to 25 terms per call) before picking any card ID, theme, visual variant (50 total: 25 Studio + 25 Shader), shape, or tech logo slug (200 verified icons). Never guess slugs like `nextjs` (use `nextdotjs`) or `vue` (use `vuedotjs`).
2. **Validate every embed.** Generate single or batch (up to 30 items) SVG / 2x PNG URLs, Markdown, HTML, and dual-theme `<picture>` snippets through `widgets(action="embed", ...)` (or `local_widget_embed` offline; note Node `@gitlytics/cli` `local_widget_embed` supports `live_badge` metrics `views`, `clones`, and `stars`). Never hand-craft query strings.
3. **Visual coherence.** Pick ONE unified theme family (or matched dark + light pair) and ONE primary visual variant across the same README via `defaults={...}`.
4. **Portfolio write safety.** Reading `portfolio(action="get")` is read-only; **always ask for explicit human confirmation** before calling `portfolio(action="update")` or `portfolio(action="generate_brief")` (`write:portfolio`).
5. **No auth needed for widgets.** `widgets` (`catalog`, `embed`, `studio`) and `public_profile` work with zero login.

## Workflow

### A. README Cards & Badges (`widgets`)
1. Inspect repository manifests (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `Dockerfile`, `.github/workflows/`) to detect the real stack, package names, and `owner/repo`.
2. Call `widgets(action="catalog", section="logos", queries=[...])` once for all detected technologies, plus `sections=["cards", "themes", "variants", "shapes"], compact=True` if selecting card/theme styling.
3. Call `widgets(action="embed", ...)` with `defaults` and `items=[...]` (`card`, `tech_badge`, `static_badge`, `live_badge` supporting `views`/`clones`/`stars`/`used_by`/`openssf` in Cloud MCP and `views`/`clones`/`stars` in Node `@gitlytics/cli` `local_widget_embed`, `pypi_badge`, `npm_badge`, `skills_badge`, `logo`). Use `kind="static_badge"` for non-brand architecture concepts (e.g. `MCP`, `RAG`).
4. To design interactively inside supported hosts, call `widgets(action="studio")` to open the Widget Studio view in the unified Gitlytics MCP App (`ui://gitlytics/badge-studio.html`).

### B. Developer Portfolio (`portfolio`)
1. Call `portfolio(action="get")` to inspect the live dossier (GitHub stats, package downloads, 12 verified coding/AI platforms, recruiter brief, and `/badge/portfolio/{slug}` badge URL) and render the Portfolio Preview view in the unified Gitlytics MCP App (`ui://gitlytics/portfolio-preview.html`).
2. Only call `portfolio(action="update")` or `portfolio(action="generate_brief")` after showing the exact changes and getting explicit user confirmation.

See [references/showcase-recipes.md](references/showcase-recipes.md) for batch badge rows, `<picture>` dark/light cards, 2-column grids, and verified slug reminders.
