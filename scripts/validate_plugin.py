"""Offline validator for gitlytics-plugin (Antigravity Plugin + Vercel npx skills)."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[1]

ALLOWED_PLUGIN_KEYS = {
    "$schema",
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "skills",
    "suggestedPrompts",
    "disabled",
    "extensions",
}
ALLOWED_LOGO_SUFFIXES = {".png", ".svg", ".jpg", ".jpeg", ".webp"}
KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ALLOWED_PUBLIC_REPOS = {
    "gitlytics",
    "gitlytics-npm",
    "gitlytics-plugin",
    "gitlytics-github-traffic-automation",
}
EXPECTED_SKILLS = (
    "gitlytics-setup",
    "gitlytics-security",
    "gitlytics-guard",
    "gitlytics-triage",
    "gitlytics-analytics",
    "gitlytics-automation",
    "gitlytics-showcase",
)
EXPECTED_AGENTS = (
    "gitlytics-pr-reviewer",
    "gitlytics-security-auditor",
    "gitlytics-autofix",
)
RETIRED_SKILL_NAMES = ("gitlytics-" + "widgets", "gitlytics-" + "badges")
ALLOWED_GITLYTICS_TOKENS = {
    *EXPECTED_SKILLS,
    *EXPECTED_AGENTS,
    "gitlytics-local",
    "gitlytics-marketplace",
    "gitlytics-dark",
    "gitlytics-ecosystem",
    "gitlytics-gate",
    "gitlytics-github-traffic-automation",
    "gitlytics-light",
    "gitlytics-npm",
    "gitlytics-plugin",
    "gitlytics-risk-gate",
    "gitlytics-signature-256",
    "gitlytics-traffic",
    "gitlytics-v0160",
}
REPO_REF_RE = re.compile(
    r"(?:github\.com/[a-zA-Z0-9_.-]+/|ameyachopade/)(gitlytics(?:-[a-z0-9-]+)?)",
    re.IGNORECASE,
)
GITLYTICS_TOKEN_RE = re.compile(r"\bgitlytics-[a-z0-9-]+\b", re.IGNORECASE)
CANONICAL_CLOUD_TOOLS = (
    "widgets",
    "portfolio",
    "gitlytics_docs",
    "public_profile",
    "package_telemetry",
    "workspace_overview",
    "repo_traffic",
    "repo_intelligence",
    "repo_health",
    "repo_security",
    "repo_guard",
    "workspace_triage",
)
CANONICAL_LOCAL_TOOLS = (
    "local_vault_summary",
    "local_query_csv_vault",
    "local_fetch_traffic",
    "local_sync_archive",
    "local_star_history",
    "local_repo_analyze",
    "local_gate_check",
    "local_release_check",
    "local_repo_audit",
    "local_test_impact",
    "local_widget_embed",
)
CANONICAL_CLOUD_TOOLSETS = ("core", "security", "triage", "showcase", "docs")
DEPRECATED_TOOL_NAMES = (
    "widget_catalog",
    "widget_embed",
    "open_widget_studio",
    "manage_portfolio",
    "local_build_widget_embed",
    "local_build_widget_batch",
    "analyze_local_repo",
    "local_analyze_repo",
)
DEPRECATED_TOOL_RE = re.compile(
    r"\b(?:" + "|".join(re.escape(name) for name in DEPRECATED_TOOL_NAMES) + r")\b"
)
STALE_VERSION_RE = re.compile(r"\bgitlytics(?:\[dashboard\])?\s*(?:>=|v)\s*0\.1[0-3]\.", re.IGNORECASE)
DISALLOWED_DESCRIPTION_TERMS = ("forge-agnostic", "outputschema", "10 canonical")
BADGE_START = "<!-- GITLYTICS:ECOSYSTEM_BADGES:START -->"
BADGE_END = "<!-- GITLYTICS:ECOSYSTEM_BADGES:END -->"
IGNORED_DIRS = {".git", "__pycache__", "node_modules"}


def _fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def _parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return {}
    lines = text.splitlines()
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return {}
    fm: dict[str, str] = {}
    current_key: str | None = None
    for line in lines[1:end_idx]:
        if ":" in line and not line.startswith((" ", "\t")):
            key, _, val = line.partition(":")
            current_key = key.strip()
            fm[current_key] = val.strip()
        elif current_key is not None:
            fm[current_key] = (fm[current_key] + " " + line.strip()).strip()
    return fm


def validate() -> list[str]:
    errors: list[str] = []

    # 1. Validate plugin.json
    plugin_json_path = PLUGIN_ROOT / "plugin.json"
    if not plugin_json_path.exists():
        _fail(errors, "Missing plugin.json")
        return errors

    plugin_data = json.loads(plugin_json_path.read_text(encoding="utf-8"))
    unknown_keys = set(plugin_data.keys()) - ALLOWED_PLUGIN_KEYS
    if unknown_keys:
        _fail(errors, f"plugin.json contains unsupported top-level keys: {sorted(unknown_keys)}")

    name = str(plugin_data.get("name", ""))
    if not KEBAB_RE.match(name):
        _fail(errors, f"plugin.json name must be lowercase kebab-case, got {name!r}")

    prompts = plugin_data.get("suggestedPrompts", [])
    if not isinstance(prompts, list) or not (1 <= len(prompts) <= 3):
        _fail(errors, "plugin.json suggestedPrompts must contain 1 to 3 entries")

    desc_lower = str(plugin_data.get("description", "")).lower()
    for term in DISALLOWED_DESCRIPTION_TERMS:
        if term in desc_lower:
            _fail(errors, f"plugin.json description contains disallowed term: {term!r}")

    logo_rel = plugin_data.get("logo")
    if logo_rel:
        if str(logo_rel).startswith(("http://", "https://", "/")):
            _fail(errors, f"plugin.json logo must be a relative path, got {logo_rel!r}")
        logo_path = PLUGIN_ROOT / str(logo_rel)
        if not logo_path.exists():
            _fail(errors, f"plugin.json logo target does not exist: {logo_path}")
        if logo_path.suffix.lower() not in ALLOWED_LOGO_SUFFIXES:
            _fail(errors, f"Unsupported logo extension: {logo_path.suffix}")

    # 2. Validate MCP configs shared by Antigravity, Claude Code, Grok Build, and Codex
    for cfg_name in ("mcp_config.json", "mcp_config.local.json", ".mcp.json"):
        cfg_path = PLUGIN_ROOT / cfg_name
        if not cfg_path.exists():
            _fail(errors, f"Missing {cfg_name}")
            continue
        cfg_data = json.loads(cfg_path.read_text(encoding="utf-8"))
        servers = cfg_data.get("mcpServers")
        if not isinstance(servers, dict) or not servers:
            _fail(errors, f"{cfg_name} must define a non-empty mcpServers map")
            continue
        for srv_name, srv_cfg in servers.items():
            if not srv_name.startswith("gitlytics"):
                _fail(errors, f"{cfg_name} server '{srv_name}' must be prefixed with 'gitlytics'")
            if not isinstance(srv_cfg, dict) or ("url" not in srv_cfg and "command" not in srv_cfg):
                _fail(errors, f"{cfg_name} server '{srv_name}' must specify 'url' or 'command'")

    # 2b. Validate multi-host manifests and version alignment
    plugin_version = str(plugin_data.get("version", ""))
    for rel_manifest in (
        "server.json",
        ".claude-plugin/plugin.json",
        ".claude-plugin/marketplace.json",
        ".codex-plugin/plugin.json",
    ):
        manifest_path = PLUGIN_ROOT / rel_manifest
        if not manifest_path.exists():
            _fail(errors, f"Missing {rel_manifest}")
            continue
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if rel_manifest.endswith("marketplace.json"):
            versions = {str(p.get("version", "")) for p in manifest.get("plugins", [])}
            if versions != {plugin_version}:
                _fail(errors, f"{rel_manifest} plugin versions {sorted(versions)} must equal {plugin_version}")
        elif str(manifest.get("version", "")) != plugin_version:
            _fail(errors, f"{rel_manifest} version must equal plugin.json version {plugin_version}")
    for rel_manifest in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
        manifest_path = PLUGIN_ROOT / rel_manifest
        if manifest_path.exists():
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            for key in ("skills", "mcpServers", "agents"):
                target = manifest.get(key)
                if isinstance(target, str):
                    if not target.startswith("./") or ".." in target:
                        _fail(errors, f"{rel_manifest} {key} path must start with ./ and stay inside the plugin")
                    elif not (PLUGIN_ROOT / target).exists():
                        _fail(errors, f"{rel_manifest} {key} target does not exist: {target}")
    opencode_path = PLUGIN_ROOT / "opencode.json"
    if not opencode_path.exists():
        _fail(errors, "Missing opencode.json")
    else:
        opencode = json.loads(opencode_path.read_text(encoding="utf-8"))
        oc_servers = opencode.get("mcp", {}).get("servers", {})
        if "gitlytics" not in oc_servers:
            _fail(errors, "opencode.json must define mcp.servers.gitlytics")

    # 2c. Validate delegate agents
    agents_dir = PLUGIN_ROOT / "agents"
    for agent_name in EXPECTED_AGENTS:
        agent_path = agents_dir / f"{agent_name}.md"
        if not agent_path.exists():
            _fail(errors, f"Missing agents/{agent_name}.md")
            continue
        afm = _parse_frontmatter(agent_path.read_text(encoding="utf-8"))
        if afm.get("name") != agent_name:
            _fail(errors, f"{agent_path} frontmatter name must be {agent_name!r}")
        if not afm.get("description"):
            _fail(errors, f"{agent_path} frontmatter is missing description")

    # 3. Validate rules/AGENTS.md (no YAML frontmatter)
    rules_path = PLUGIN_ROOT / "rules" / "AGENTS.md"
    if not rules_path.exists():
        _fail(errors, "Missing rules/AGENTS.md")
    else:
        rules_text = rules_path.read_text(encoding="utf-8")
        if rules_text.startswith("---"):
            _fail(errors, "rules/AGENTS.md must not include YAML frontmatter")

    # 4. Validate skills/* for Antigravity + Vercel npx skills (skills.sh)
    skills_dir = PLUGIN_ROOT / "skills"
    if not skills_dir.is_dir():
        _fail(errors, "Missing skills/ directory")
    else:
        skill_dirs = [p for p in sorted(skills_dir.iterdir()) if p.is_dir()]
        if not skill_dirs:
            _fail(errors, "skills/ contains no skill subdirectories")
        found_skills = {p.name for p in skill_dirs}
        for missing in sorted(set(EXPECTED_SKILLS) - found_skills):
            _fail(errors, f"Missing expected skill folder skills/{missing}")
        for retired in sorted(found_skills & set(RETIRED_SKILL_NAMES)):
            _fail(errors, f"Retired skill folder must be removed: skills/{retired}")
        for sdir in skill_dirs:
            skill_md = sdir / "SKILL.md"
            if not skill_md.exists():
                _fail(errors, f"Missing SKILL.md in {sdir}")
                continue
            text = skill_md.read_text(encoding="utf-8")
            line_count = len(text.splitlines())
            if line_count >= 500:
                _fail(errors, f"{skill_md} has {line_count} lines (must be < 500)")
            fm = _parse_frontmatter(text)
            if fm.get("name") != sdir.name:
                _fail(errors, f"{skill_md} frontmatter name {fm.get('name')!r} must match folder {sdir.name!r}")
            if not fm.get("description"):
                _fail(errors, f"{skill_md} frontmatter is missing description")

            # Verify relative markdown reference links exist
            for match in re.finditer(r"\[[^\]]+\]\((references/[^)]+)\)", text):
                ref_target = sdir / match.group(1)
                if not ref_target.exists():
                    _fail(errors, f"{skill_md} broken reference link: {match.group(1)}")

            evals_path = sdir / "evals" / "evals.json"
            if not evals_path.exists():
                _fail(errors, f"Missing evals/evals.json in {sdir}")
            else:
                evals_data = json.loads(evals_path.read_text(encoding="utf-8"))
                if evals_data.get("skill_name") != sdir.name:
                    _fail(errors, f"{evals_path} skill_name mismatch")
                if not evals_data.get("evals"):
                    _fail(errors, f"{evals_path} has no evals")

    # 5. Validate README canonical tool/toolset coverage and managed badge block
    readme_path = PLUGIN_ROOT / "README.md"
    if not readme_path.exists():
        _fail(errors, "Missing README.md")
    else:
        readme_text = readme_path.read_text(encoding="utf-8")
        if BADGE_START not in readme_text or BADGE_END not in readme_text:
            _fail(errors, "README.md is missing managed ecosystem badge block markers")
        for tool_name in CANONICAL_CLOUD_TOOLS:
            if f"`{tool_name}`" not in readme_text:
                _fail(errors, f"README.md is missing canonical Cloud MCP tool `{tool_name}`")
        for tool_name in CANONICAL_LOCAL_TOOLS:
            if f"`{tool_name}`" not in readme_text:
                _fail(errors, f"README.md is missing canonical Local MCP tool `{tool_name}`")
        for ts_name in CANONICAL_CLOUD_TOOLSETS:
            if f"`{ts_name}`" not in readme_text:
                _fail(errors, f"README.md is missing canonical Cloud MCP toolset `{ts_name}`")

    # 6. Validate all JSON files and hygiene/privacy/tool-name rules across text files
    for path in sorted(PLUGIN_ROOT.rglob("*")):
        if not path.is_file() or any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in ALLOWED_LOGO_SUFFIXES:
            continue
        rel = path.relative_to(PLUGIN_ROOT)
        content = path.read_text(encoding="utf-8", errors="ignore")

        if path.suffix.lower() == ".json":
            try:
                json.loads(content)
            except json.JSONDecodeError as exc:
                _fail(errors, f"Invalid JSON in {rel}: {exc}")

        if "\u2013" in content or "\u2014" in content:
            _fail(errors, f"Em or en dash found in {rel}")
        if rel.as_posix() != "scripts/validate_plugin.py":
            if "\u2728" in content or "Sparkles" in content:
                _fail(errors, f"Sparkle icon or Sparkles reference found in {rel}")

        for match in REPO_REF_RE.finditer(content):
            repo_slug = match.group(1).lower()
            if repo_slug not in ALLOWED_PUBLIC_REPOS:
                _fail(errors, f"Disallowed GitHub repo reference '{repo_slug}' in {rel}")

        for match in GITLYTICS_TOKEN_RE.finditer(content):
            token = match.group(0).lower()
            if token not in ALLOWED_GITLYTICS_TOKENS:
                _fail(errors, f"Unexpected gitlytics-* identifier '{token}' in {rel}")

        if rel.as_posix() == "scripts/validate_plugin.py":
            continue

        if "10 canonical" in content.lower():
            _fail(errors, f"Stale '10 canonical' count found in {rel}")
        if STALE_VERSION_RE.search(content):
            _fail(errors, f"Stale CLI version pin (< 0.15.0) found in {rel}")

        for line_no, line in enumerate(content.splitlines(), start=1):
            lower_line = line.lower()
            is_alias_note = "alias" in lower_line or "legacy" in lower_line
            if "health-scorecard.html" in lower_line and not is_alias_note:
                _fail(errors, f"Legacy UI URI health-scorecard.html found without alias note in {rel}:{line_no}")
            if not is_alias_note:
                for dep in DEPRECATED_TOOL_RE.findall(line):
                    _fail(errors, f"Deprecated MCP tool '{dep}' found without alias note in {rel}:{line_no}")

    return errors


if __name__ == "__main__":
    found_errors = validate()
    if found_errors:
        for err in found_errors:
            print(f"FAIL: {err}", file=sys.stderr)
        sys.exit(1)
    print("PASS: All plugin and npx skills validation checks succeeded.")
