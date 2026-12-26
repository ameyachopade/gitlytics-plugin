---
name: gitlytics-badges
description: >-
  Generate clean, high-contrast GitHub README tech-stack badges, brand logo
  capsules (200 verified tech icons), custom concept capsules, live GitHub
  views/clones/stars badges, live ecosystem badges (`used_by.svg` ecosyste.ms
  dependents & `openssf.svg` deps.dev OpenSSF Scorecard), and live PyPI/npm
  version badges using Gitlytics (api.gitlytics.dev). Trigger whenever the user
  asks for README badges, tech stack pills, Shields.io alternatives, PyPI/npm
  version badges, OpenSSF Scorecard or Used By badges, license/status badges,
  or icon rows for a repository README.
---

# Gitlytics Badges Skill

Build cohesive, theme-adapted SVG badge strips for repository READMEs using the Gitlytics hosted badge engine (`https://api.gitlytics.dev`): 200 verified tech logos, 50 unified themes, 50 visual variants (25 Studio + 25 Shader), and 8 badge shapes (`rounded`, `pill`, `square`, `chamfer`, `chevron`, `ticket`, `tag`, `shield`).

## Non-Negotiable Rules

1. **Always verify logo slugs first (in one batch call).** Call `widgets(action="catalog", section="logos", queries=[...])` for the whole detected stack (up to 25 terms per call) before building badges. Never guess a slug like `nextjs` (the verified slug is `nextdotjs`) or `vue` (`vuedotjs`).
2. **Always validate via `widgets(action="embed", ...)` (supports both single and batch `items`).** Never hand-write raw query strings.
3. **Match one theme and one variant across the whole strip.** Pick one theme from `widgets(action="catalog", sections=["themes", "variants", "shapes"], compact=True)` (e.g. `gitlytics-dark`, `tokyonight`, `dracula`, `catppuccin-mocha`, `nord`, `scientific-lab`) and one variant from the 50 visual variants (25 Studio + 25 Shader, e.g. `clay`, `bento`, `flat`, `glass`, `neobrutal`, `terminal`), and pass them once in `widgets(action="embed", defaults={...}, ...)`.
4. **Use custom concept capsules for non-brand terms.** For architecture concepts without a brand logo (e.g. `MCP`, `RAG`, `GraphQL Federation`), use `kind="static_badge"` without inventing a fake logo slug.

## Workflow

### Step 1: Detect Real Stack from Manifests
Inspect `package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod`, `Dockerfile`, or `.github/workflows/` to gather exact versions, license, and PyPI/npm package names (if applicable).

### Step 2: Resolve Verified Slugs and Theme
- Call `widgets(action="catalog", section="logos", queries=[...])` once with all detected technologies (up to 25 terms) to resolve verified slugs and aliases (`postgres` -> `postgresql`, `nextjs` -> `nextdotjs`).
- If choosing a theme, variant, or shape, call `widgets(action="catalog", sections=["themes", "variants", "shapes"], compact=True, response_format="concise")`.

### Step 3: Generate Validated Badges in One Batch Call
Call `widgets(action="embed", ...)` with `items=[...]` (up to 30), shared `defaults` (e.g. `theme`, `variant`, `shape`, `owner`, `repo`), `format="markdown"` (or `"html"` / `"picture"`), and `layout="inline_markdown"` (or `"centered_html"`):
- **Tech stack capsule (`kind="tech_badge"`)**: `slug`, `style="icon_label_value"` (or `"icon_label"`), `label`, `value`, optional `href`.
- **Static status / license / link badge (`kind="static_badge"`)**: `label`, `message`, optional `slug`, `color`, `href`.
- **Live GitHub repo & ecosystem metric (`kind="live_badge"`)**: `owner`, `repo`, `metric` (`views`, `clones`, `stars`, `used_by` for ecosyste.ms dependents via `/api/badge/{owner}/{repo}/used_by.svg`, or `openssf` for deps.dev OpenSSF Scorecard via `/api/badge/{owner}/{repo}/openssf.svg`), optional `color`, `hide_border`, `href`.
- **Live PyPI / npm / skills.sh version badges**: `kind="pypi_badge"` (`package_name`), `kind="npm_badge"` (`package_name`, supports scoped `@org/pkg`), `kind="skills_badge"` (`owner`, `repo`, optional `skills_path`), optional `label`, `color`, `hide_border`, `href`.
- **Standalone logo icon (`kind="logo"`)**: `slug`, `shape`, optional `color`, `width`.

For a single standalone badge, call `widgets(action="embed", ...)` directly with the widget fields (or call `widgets(action="studio")` to launch the interactive Badge & Widget Studio MCP App). In local stdio MCP mode (`gitlytics mcp`), use `local_widget_embed`.

### Step 4: Format Cleanly
Use the ready-to-paste `combined_snippet` returned by `widgets(action="embed", ...)`, or consult [references/badge-recipes.md](references/badge-recipes.md) for grouped badge rows (top status strip vs. dedicated tech-stack section) and crisp spacing patterns.
