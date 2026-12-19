#!/usr/bin/env python3
"""Repository-wide static validation for KaryaPilot skills and Antigravity agents."""
from __future__ import annotations
import argparse, re, sys
from pathlib import Path
try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["## Purpose", "## When to Use", "## When Not to Use", "## Required Inputs", "## Optional Inputs", "## Workflow", "## Analysis Rules", "## Output Format", "## Error Handling", "## Security and Privacy", "## Limitations", "## Examples"]
AGENT_FIELDS = {"name","description","tools","excludeDefaultComponents","mainAgent","subagent","model","commandExecutionPolicy","permissionMode","mcpServers","skills","plugins","rules","agents","hooks"}
AGENT_TOOLS = {"read_file","edit_file","write_file","run_command","search_web","send_message"}
MODELS = {"inherit","flash","pro"}
COMMAND_POLICIES = {"off","auto","eager","sandbox"}
EXCLUDED_DIRS = {".git",".venv","venv","__pycache__",".pytest_cache",".mypy_cache","node_modules","dist","coverage"}
TEXT_SUFFIXES = {".md",".txt",".csv",".json",".yaml",".yml",".py",".toml",".ini",".cfg",".sh"}
SECRET_PATTERNS = [
    (re.compile(r"(?i)\bsk-(?:proj-)?[A-Za-z0-9_-]{24,}\b"), "possible API secret"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"), "possible GitHub token"),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}\b"), "possible GitHub token"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "possible AWS access key"),
    (re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"), "possible Google API key"),
    (re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b"), "possible Slack token"),
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"), "private key block"),
]

def parse_frontmatter(text):
    if not text.startswith("---\n"): raise ValueError("YAML frontmatter missing")
    end = text.find("\n---\n", 4)
    if end < 0: raise ValueError("closing frontmatter delimiter missing")
    if yaml is None: raise ValueError("install requirements-dev.txt for PyYAML")
    data = yaml.safe_load(text[4:end]) or {}
    if not isinstance(data, dict): raise ValueError("frontmatter must be a mapping")
    return data, text[end+5:]

def validate_skill(folder):
    errors, warnings = [], []
    file = folder / "SKILL.md"
    if not file.is_file(): return [f"{folder}: missing SKILL.md"], warnings
    try: meta, body = parse_frontmatter(file.read_text(encoding="utf-8"))
    except Exception as e: return [f"{file}: {e}"], warnings
    name, desc = meta.get("name"), meta.get("description")
    if not isinstance(name, str) or not name.strip() or len(name)>64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name or ""):
        errors.append(f"{file}: invalid or missing skill name")
    if name != folder.name: errors.append(f"{file}: skill name does not match directory")
    if not isinstance(desc, str) or not desc.strip() or len(desc)>1024: errors.append(f"{file}: description missing or >1024 chars")
    if "compatibility" in meta and (not isinstance(meta["compatibility"], str) or not meta["compatibility"].strip() or len(meta["compatibility"])>500):
        errors.append(f"{file}: compatibility must be 1-500 chars")
    metadata = meta.get("metadata", {})
    if metadata is not None and (not isinstance(metadata,dict) or not all(isinstance(k,str) and isinstance(v,str) for k,v in metadata.items())):
        errors.append(f"{file}: metadata must map strings to strings")
    for heading in REQUIRED:
        if heading not in body: errors.append(f"{file}: missing {heading}")
    for md in folder.rglob("*.md"):
        source = md.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", source):
            target = target.split("#",1)[0].split("?",1)[0].strip()
            if not target or target.startswith(("http://","https://","mailto:","file://")):
                continue
            resolved = (md.parent / target).resolve()
            try:
                resolved.relative_to(folder.resolve())
            except ValueError:
                errors.append(f"{md}: relative link escapes skill directory")
                continue
            if not resolved.exists():
                errors.append(f"{md}: broken relative link")
    cases = folder/"tests"/"test-cases.md"
    if not cases.exists(): warnings.append(f"{folder}: no documented test cases")
    elif len(re.findall(r"^\|\s*`?(?:[A-Z]{2,}-)?\d{2,3}`?\s*\|", cases.read_text(encoding="utf-8"), re.M)) < 8:
        warnings.append(f"{folder}: fewer than 8 documented test cases")
    return errors, warnings

def validate_agents(root):
    errors, main_count = [], 0
    folder = root/".agents"/"agents"
    if not folder.is_dir(): return [f"missing agent folder: {folder}"]
    for file in sorted(folder.glob("*.md")):
        try: meta, _ = parse_frontmatter(file.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"{file}: {e}")
            continue
        name, desc = meta.get("name"), meta.get("description")
        if not isinstance(name,str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name or "") or name != file.stem:
            errors.append(f"{file}: agent name must match kebab-case filename")
        if not isinstance(desc,str) or not desc.strip(): errors.append(f"{file}: missing description")
        unknown = set(meta)-AGENT_FIELDS
        if unknown: errors.append(f"{file}: unsupported frontmatter fields {sorted(unknown)}")
        if meta.get("mainAgent") is True: main_count += 1
        for key in ("mainAgent","subagent","excludeDefaultComponents"):
            if key in meta and not isinstance(meta[key],bool): errors.append(f"{file}: {key} must be boolean")
        if "model" in meta and meta["model"] not in MODELS: errors.append(f"{file}: invalid model tier")
        if "commandExecutionPolicy" in meta and meta["commandExecutionPolicy"] not in COMMAND_POLICIES: errors.append(f"{file}: invalid command execution policy")
        tools = meta.get("tools", [])
        if not isinstance(tools,list) or not all(isinstance(x,str) for x in tools): errors.append(f"{file}: tools must be a list of strings")
        elif set(tools)-AGENT_TOOLS: errors.append(f"{file}: unknown tools {sorted(set(tools)-AGENT_TOOLS)}")
        skills = meta.get("skills", [])
        if not isinstance(skills,list) or not all(isinstance(x,str) for x in skills): errors.append(f"{file}: skills must be a list of relative paths")
        else:
            for skill in skills:
                resolved = (file.parent / skill).resolve()
                try:
                    resolved.relative_to((root / ".agents" / "skills").resolve())
                    inside_skill_root = True
                except ValueError:
                    inside_skill_root = False
                if skill.startswith(("/", "http://", "https://")) or not inside_skill_root or not (resolved / "SKILL.md").is_file():
                    errors.append(f"{file}: unresolved or out-of-scope relative skill path")
    if main_count != 1: errors.append(f"exactly one agent must have mainAgent: true; found {main_count}")
    return errors

def scan_repository_secrets(root):
    errors = []
    for path in root.rglob("*"):
        if any(part in EXCLUDED_DIRS for part in path.relative_to(root).parts):
            continue
        rel = path.relative_to(root)
        if path.is_symlink():
            errors.append(f"{rel}: symlinks are not allowed in repository content")
            continue
        if not path.is_file():
            continue
        if (path.name.startswith(".env") and path.name != ".env.example") or path.name in {"credentials.json","credentials.yml","credentials.yaml"}:
            errors.append(f"{rel}: sensitive file must not be committed")
            continue
        if path.suffix.lower() in {".pem",".key",".p12",".pfx"}:
            errors.append(f"{rel}: private key/certificate file must not be committed")
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES or path.stat().st_size > 3_000_000: continue
        try: content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError,OSError): continue
        for pattern,label in SECRET_PATTERNS:
            if pattern.search(content): errors.append(f"{rel}: {label}")
    return errors

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,default=ROOT)
    root=parser.parse_args().root.resolve()
    skill_root=root/".agents"/"skills"
    if not skill_root.is_dir():
        print(f"ERROR: missing {skill_root}")
        return 2
    errors, warnings = [], []
    skills=sorted(x for x in skill_root.iterdir() if x.is_dir())
    for folder in skills:
        e,w=validate_skill(folder)
        errors.extend(e); warnings.extend(w)
        print(f"{'FAIL' if e else 'PASS'}  {folder.name}")
    errors.extend(validate_agents(root))
    errors.extend(scan_repository_secrets(root))
    for required in ("README.md","LICENSE","CHANGELOG.md","CONTRIBUTING.md"):
        if not (root/required).is_file(): errors.append(f"missing repository file {required}")
    if (root / "LICENSE").is_file() and not (root / "LICENSE").read_text(encoding="utf-8").startswith("MIT License"):
        errors.append("root license is not MIT")
    agent_count=len(list((root/".agents"/"agents").glob("*.md")))
    print(f"\nSkills: {len(skills)} | Agents: {agent_count} | Errors: {len(errors)} | Warnings: {len(warnings)}")
    if warnings:
        print(f"WARN: {len(warnings)} non-blocking checks; details are suppressed from CI logs.")
    if errors:
        print(f"ERROR: {len(errors)} validation checks failed. Detailed paths and matched content are intentionally not echoed to avoid leaking sensitive identifiers.")
    return 1 if errors else 0

if __name__ == "__main__": sys.exit(main())
