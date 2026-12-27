# Gitlytics Automation, Risk-Gate & Self-Hosting Templates

## 1. Companion GitHub Action (`.github/workflows/gitlytics-traffic.yml`)

Runs on the 1st, 8th, 15th, and 22nd of each month (7-day cadence so a missed run never loses data past GitHub's 14-day window) and supports manual triggers:

```yaml
name: Gitlytics Traffic Archive

on:
  schedule:
    - cron: "0 0 1,8,15,22 * *"
  workflow_dispatch:

permissions:
  contents: write

jobs:
  snapshot:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Sync GitHub traffic archive
        uses: ameyachopade/gitlytics-github-traffic-automation@v1.2.0
        with:
          traffic_token: ${{ secrets.TRAFFIC_TOKEN }}
          repository: ${{ github.repository }}
          data_dir: "./data"
          include_private: "false"
```

Setup checklist:
1. Create a fine-grained GitHub Personal Access Token with **Administration: Read** + **Metadata: Read** (or classic `repo` traffic read).
2. Save it under **Repository Settings -> Secrets and variables -> Actions** as `TRAFFIC_TOKEN`.
3. Run the workflow once via **Actions -> Gitlytics Traffic Archive -> Run workflow**.

## 2. Local CLI Scheduled Sync (`gitlytics v0.14.0+`)

```bash
pip install "gitlytics>=0.14.0"
# Optional pandas/numpy extra for dataframe workflows:
# pip install "gitlytics[dataframe]>=0.14.0"
export GITLYTICS_TOKEN="your_token_in_env_only"

# One-shot snapshot + React dashboard JSON export
gitlytics sync --data-dir "./data" --public-only --export-json "./data/export.json"

# Continuous daily sync at 11:00 PM
gitlytics sync --data-dir "./data" --public-only --schedule-cron "0 23 * * *"
```

## 3. Declarative `.gitlytics.yml` Rules & Local Pre-Commit Risk Gate (`gitlytics v0.14.0+`)

Create `.gitlytics.yml` (or `.gitlytics.yaml`) at the repository root (parsed safely with stdlib only, no PyYAML or `eval`):

```yaml
rules:
  - id: auth-review-required
    pattern: "src/auth/**"
    severity: high
    title: "Authentication change guardrail"
    message: "Changes under src/auth/** require security tests and explicit reviewer sign-off."
    enabled: true
  - id: schema-migration-sync
    pattern: "migrations/**"
    severity: medium
    message: "Verify rollback safety and schema contract tests before merging."
```

Run the pure-Git offline behavioral risk gate and audit in a pre-commit hook, CI check, or local stdio MCP (`local_repo_analyze`, `local_gate_check`, `local_release_check`, `local_repo_audit`):

```bash
# Evaluate currently staged files (zero network or token required)
gitlytics analyze . --staged --bucket source_code --profile auto --json

# Evaluate explicit target files before editing
gitlytics analyze . --files src/auth/session.py src/api/router.py --bucket source_code --json

# Full 90-day 4-pillar offline health report with profile override (auto | solo_oss | team)
gitlytics analyze . --days 90 --bucket source_code --profile solo_oss --json

# Offline pure-Git repository intelligence & architecture audit
gitlytics audit . --days 90 --json

# Hardened local stdio MCP server with toolsets & prompt-injection lockdown
gitlytics mcp --data-dir "./data" --readonly --lockdown --toolsets vault,git,widgets
```

## 4. Local / Self-Hosted Dashboard

```bash
pip install "gitlytics[dashboard]>=0.14.0"

# Safe default: loopback only (127.0.0.1:8000)
gitlytics dashboard --data-dir "./data"

# Non-loopback bind (ONLY behind an authenticated reverse proxy / private VPN)
gitlytics dashboard --host 0.0.0.0 --port 8000 --public-bind --data-dir "./data"
```

## 5. Python SDK Pipeline

```python
import os
import gitlytics

gitlytics.sync(
    token=os.environ["GITLYTICS_TOKEN"],
    data_dir="./data",
    output_mode="monthly",
    export_json="./data/export.json",
    export_public_only=True,
    public_only=True,
)
```

## 6. Hardened Headless CI MCP Headers

When calling `https://api.gitlytics.dev/mcp` (or `/mcp/x/core` / `/mcp/x/security`) from CI with a scoped `glt_live_...` API key:

```text
Authorization: Bearer ${GITLYTICS_API_KEY}
X-MCP-Toolsets: core,security
X-MCP-Readonly: true
X-MCP-Lockdown: true
```
