# Gitlytics Showcase Recipes (Cards, Badges & Portfolio)

Use these layouts with validated URLs returned by `widgets(action="embed", ...)` (or `local_widget_embed` in offline stdio mode).

## 1. One-Call Batch Badge Row (`widgets(action="embed")`)

```json
{
  "action": "embed",
  "defaults": {
    "theme": "gitlytics-dark",
    "variant": "clay",
    "owner": "owner",
    "repo": "repo"
  },
  "format": "markdown",
  "layout": "inline_markdown",
  "items": [
    {"kind": "tech_badge", "slug": "python", "href": "https://python.org"},
    {"kind": "tech_badge", "slug": "fastapi"},
    {"kind": "live_badge", "metric": "stars"},
    {"kind": "live_badge", "metric": "openssf"},
    {"kind": "static_badge", "label": "License", "message": "Apache 2.0"}
  ]
}
```

Live repo & ecosystem badge endpoints use `/api/badge/{owner}/{repo}/{metric}.svg` (`stars`, `views`, `clones`, `used_by`, `openssf`).

## 2. Dual Light/Dark Mode Profile Card (`<picture>`)

Request `dark_theme` and `light_theme` in `widgets(action="embed", ...)`:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="DARK_CARD_URL" />
  <source media="(prefers-color-scheme: light)" srcset="LIGHT_CARD_URL" />
  <img alt="GitHub Profile Card" src="DARK_CARD_URL" width="100%" />
</picture>
```

## 3. Two-Column Profile Card Grid

```html
<div align="center">
  <table>
    <tr>
      <td align="center" width="50%">
        <img src="LEFT_CARD_URL" alt="Left Card" width="98%" />
      </td>
      <td align="center" width="50%">
        <img src="RIGHT_CARD_URL" alt="Right Card" width="98%" />
      </td>
    </tr>
  </table>
</div>
```

## 4. Recommended Theme & Variant Pairings

Choose from 50 unified themes and 50 visual variants (25 Studio + 25 Shader):
- **Warm Studio Default:** `gitlytics-dark` / `gitlytics-light` with `variant="clay"` and `shape="squircle"`.
- **Developer Dark Classic:** `tokyonight`, `dracula`, `catppuccin-mocha`, or `nord` with `variant="bento"` or `variant="flat"`.
- **Crisp Technical / Docs:** `scientific-lab` or `professional-ivory` with `variant="professional"` and `shape="rounded"`.
- **High-Energy / Terminal:** `synthwave84` or `cyberpunk-2077` with `variant="terminal"` or `variant="neobrutal"`.

## 5. Verified Tech Logo Slug Reminders

Always confirm with `widgets(action="catalog", section="logos", queries=[...])`:
- Next.js -> `nextdotjs`
- Node.js -> `nodedotjs`
- Vue.js -> `vuedotjs`
- C++ -> `cplusplus`
- C# -> `csharp`
- Tailwind CSS -> `tailwindcss`
- PostgreSQL -> `postgresql`
- GitHub Actions -> `githubactions`

## 6. Developer Portfolio (`portfolio.gitlytics.dev`)

Supports 12 coding & AI platforms: LeetCode, GeeksforGeeks, Codeforces, CodeChef, HackerRank, AtCoder, Codewars, Hugging Face, Kaggle, Stack Overflow, TryHackMe, and Credly, plus live SVG badge `/badge/portfolio/{slug}`.
