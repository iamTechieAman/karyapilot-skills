#!/usr/bin/env python3
"""Export KaryaPilot portable skills and workspace agents into Claude Code layout.

This is a local format conversion. It does not launch Claude Code or test model behaviour.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = Path(".agents/skills")
AGENT_ROOT = Path(".agents/agents")
TOOL_MAP = {
    "read_file": ["Read", "Grep", "Glob"],
    "edit_file": ["Edit"],
    "write_file": ["Write"],
    "run_command": ["Bash"],
    "search_web": ["WebSearch", "WebFetch"],
    # Antigravity send_message has no one-to-one portable equivalent; the
    # parent receives a Claude subagent's returned summary instead.
    "send_message": [],
}
VALID_TOOLS = {"Read", "Grep", "Glob", "Edit", "Write", "Bash", "WebSearch", "WebFetch"}

class ExportError(Exception):
    """Raised when a source package cannot be exported safely."""

def parse_frontmatter(text: str, source: Path) -> tuple[dict, str]:
    if yaml is None:
        raise ExportError("PyYAML required; run python3 -m pip install -r requirements-dev.txt")
    if not text.startswith("---\n"):
        raise ExportError(f"{source}: missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ExportError(f"{source}: missing closing YAML delimiter")
    data = yaml.safe_load(text[4:end]) or {}
    if not isinstance(data, dict):
        raise ExportError(f"{source}: frontmatter must be a YAML mapping")
    return data, text[end + 5:]

def validate_skill(folder: Path) -> dict:
    source = folder / "SKILL.md"
    if folder.is_symlink() or source.is_symlink() or not source.is_file():
        raise ExportError(f"{folder}: missing or unsafe SKILL.md")
    meta, _ = parse_frontmatter(source.read_text(encoding="utf-8"), source)
    name, description = meta.get("name"), meta.get("description")
    if not isinstance(name, str) or name != folder.name or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name or ""):
        raise ExportError(f"{source}: invalid skill name or directory mismatch")
    if re.search(r"anthropic|claude", name, re.I):
        raise ExportError(f"{source}: provider-reserved term in skill name")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ExportError(f"{source}: description must contain 1-1024 characters")
    if "compatibility" in meta and (not isinstance(meta["compatibility"], str) or len(meta["compatibility"]) > 500):
        raise ExportError(f"{source}: invalid compatibility field")
    return meta

def build_export(root: Path = ROOT) -> dict[str, bytes]:
    """Build a deterministic map of export paths to content without writing files."""
    root = root.resolve()
    skill_root = root / SKILL_ROOT
    agent_root = root / AGENT_ROOT
    if not skill_root.is_dir() or not agent_root.is_dir():
        raise ExportError("canonical .agents/skills and .agents/agents directories are required")

    outputs: dict[str, bytes] = {}
    for folder in sorted(skill_root.iterdir()):
        if not folder.is_dir() or folder.name.startswith("."):
            continue
        meta = validate_skill(folder)
        for source in sorted(folder.rglob("*")):
            if source.is_symlink():
                raise ExportError(f"symlink not allowed inside skill package: {source}")
            if source.is_file():
                relative = source.relative_to(folder)
                target = Path(".claude") / "skills" / meta["name"] / relative
                outputs[target.as_posix()] = source.read_bytes()

    agent_count = 0
    for source in sorted(agent_root.glob("*.md")):
        if source.is_symlink():
            raise ExportError(f"symlink agent definition not allowed: {source}")
        meta, body = parse_frontmatter(source.read_text(encoding="utf-8"), source)
        name, description = meta.get("name"), meta.get("description")
        if not isinstance(name, str) or name != source.stem or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name or ""):
            raise ExportError(f"{source}: invalid agent name")
        if not isinstance(description, str) or len(description.strip()) < 20:
            raise ExportError(f"{source}: description is missing or too short")

        source_tools = meta.get("tools", [])
        if not isinstance(source_tools, list) or not all(isinstance(x, str) for x in source_tools):
            raise ExportError(f"{source}: tools must be a list of strings")
        unknown = set(source_tools) - set(TOOL_MAP)
        if unknown:
            raise ExportError(f"{source}: unsupported source tools {sorted(unknown)}")
        tools = sorted({tool for item in source_tools for tool in TOOL_MAP[item]})
        if not set(tools).issubset(VALID_TOOLS):
            raise ExportError(f"{source}: exporter produced an unsupported Claude tool")

        skill_names = []
        for reference in meta.get("skills", []):
            target = (source.parent / reference).resolve()
            try:
                target.relative_to(skill_root.resolve())
            except ValueError as exc:
                raise ExportError(f"{source}: referenced skill escapes canonical skill root") from exc
            skill_meta = validate_skill(target)
            skill_names.append(skill_meta["name"])
        if not skill_names:
            raise ExportError(f"{source}: at least one existing skill reference is required")

        claude_meta = {
            "name": name,
            "description": description,
            "tools": tools,
            "skills": sorted(set(skill_names)),
        }
        frontmatter = yaml.safe_dump(claude_meta, sort_keys=False, allow_unicode=True).strip()
        note = (
            "\n\n## Runtime portability note\n\n"
            "This definition was exported from a KaryaPilot workspace agent. "
            "The source host's execution policy and messaging tools are not transferred. "
            "Claude Code permissions and tool approvals remain controlled by the local workspace. "
            "Stop when a required capability is unavailable; never assume approval for external or destructive actions.\n"
        )
        rendered = f"---\n{frontmatter}\n---\n{body.rstrip()}{note}"
        target = (Path(".claude") / "agents" / f"{name}.md").as_posix()
        outputs[target] = rendered.encode("utf-8")
        agent_count += 1

    if not outputs or not agent_count:
        raise ExportError("no skills or workspace agents found")
    outputs[".claude/karyapilot-export-manifest.json"] = (
        json.dumps({
            "source": "KaryaPilot canonical .agents tree",
            "skill_count": sum(1 for p in outputs if p.startswith(".claude/skills/") and p.endswith("/SKILL.md")),
            "agent_count": agent_count,
            "status": "STATIC_EXPORT_ONLY_NOT_LIVE_TESTED",
            "notice": "Generated local files. Re-export after canonical sources change."
        }, indent=2) + "\n"
    ).encode("utf-8")
    return outputs

def install(outputs: dict[str, bytes], target_root: Path, force: bool = False) -> tuple[int, int]:
    target_root = target_root.resolve()
    written = skipped = 0
    for relative, content in sorted(outputs.items()):
        destination = (target_root / relative).resolve()
        try:
            destination.relative_to(target_root)
        except ValueError as exc:
            raise ExportError(f"destination escapes workspace: {relative}") from exc
        current = target_root
        for part in Path(relative).parts[:-1]:
            current = current / part
            if current.exists() and current.is_symlink():
                raise ExportError(f"refusing symlink destination directory: {current}")
        if destination.exists():
            if destination.is_symlink():
                raise ExportError(f"refusing symlink destination file: {destination}")
            if destination.read_bytes() == content:
                skipped += 1
                continue
            if not force:
                raise ExportError(f"{destination} already contains different content; review and rerun with --force")
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.parent.is_symlink():
            raise ExportError(f"refusing symlink destination parent: {destination.parent}")
        destination.write_bytes(content)
        written += 1
    return written, skipped

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="validate the export plan without writing files (default)")
    mode.add_argument("--install", action="store_true", help="write output into <target>/.claude/")
    parser.add_argument("--target", type=Path, default=ROOT, help="workspace root; defaults to this repo")
    parser.add_argument("--force", action="store_true", help="overwrite differing generated KaryaPilot files")
    args = parser.parse_args()
    if args.force and not args.install:
        parser.error("--force can only be used together with --install")
    try:
        outputs = build_export(ROOT)
        skill_count = sum(1 for p in outputs if p.startswith(".claude/skills/") and p.endswith("/SKILL.md"))
        agent_count = sum(1 for p in outputs if p.startswith(".claude/agents/") and p.endswith(".md"))
        if args.install:
            written, skipped = install(outputs, args.target, args.force)
            print(f"Claude Code export installed: {skill_count} skills, {agent_count} subagents; {written} written, {skipped} unchanged.")
        else:
            print(f"Claude Code export check passed: {skill_count} skills, {agent_count} subagents. No files written; live runtime not tested.")
        return 0
    except (ExportError, OSError, ValueError) as exc:
        print(f"Claude Code export failed: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
