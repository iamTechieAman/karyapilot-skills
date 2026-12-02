#!/usr/bin/env python3
"""
KaryaPilot Labs — Automated Skill QA Validator
Validates Agent Skills open-specification compliance, required sections,
internal file links, CSV schemas, and basic security hygiene.
"""

import csv
import os
import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    "## Purpose",
    "## When to Use",
    "## When Not to Use",
    "## Required Inputs",
    "## Optional Inputs",
    "## Workflow",
    "## Analysis Rules",
    "## Output Format",
    "## Error Handling",
    "## Security and Privacy",
    "## Limitations",
    "## Examples",
]

SECRET_PATTERNS = [
    (r"sk-[A-Za-z0-9]{20,}", "Potential OpenAI/Stripe-style secret key"),
    (r"AIza[0-9A-Za-z\-_]{35}", "Potential Google API key"),
    (r"ghp_[A-Za-z0-9]{36}", "Potential GitHub personal access token"),
    (r"AKIA[0-9A-Z]{16}", "Potential AWS access key ID"),
    (r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----", "Private key block"),
]


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None, "SKILL.md must start with YAML frontmatter delimiter '---'"
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        return None, "SKILL.md missing closing YAML frontmatter delimiter '---'"
    raw_yaml = text[4:end_idx]
    body = text[end_idx + 5 :]
    data = {}
    current_key = None
    for line in raw_yaml.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith("  ") and current_key:
            # nested key-value under metadata
            if not isinstance(data.get(current_key), dict):
                data[current_key] = {}
            sub = line.strip()
            if ":" in sub:
                k, v = sub.split(":", 1)
                data[current_key][k.strip()] = v.strip().strip('"').strip("'")
        elif ":" in line:
            k, v = line.split(":", 1)
            k = k.strip()
            v = v.strip().strip('"').strip("'")
            data[k] = v if v else {}
            current_key = k
    return (data, body), None


def validate_skill(skill_dir: Path) -> int:
    errors = []
    warnings = []

    if not skill_dir.is_dir():
        print(f"FAIL: Skill directory does not exist: {skill_dir}")
        return 1

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        print(f"FAIL: Missing SKILL.md in {skill_dir}")
        return 1

    content = skill_md.read_text(encoding="utf-8")
    parsed, err = parse_frontmatter(content)
    if err:
        errors.append(err)
        data, body = {}, content
    else:
        data, body = parsed

    # 1. Name validation
    name = data.get("name", "")
    if not isinstance(name, str) or not name:
        errors.append("Frontmatter missing required 'name' field")
    else:
        if len(name) > 64:
            errors.append(f"Skill name exceeds 64 chars: {len(name)}")
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
            errors.append(
                f"Skill name '{name}' must be lowercase alphanumeric with single hyphens only"
            )
        if name != skill_dir.name:
            errors.append(
                f"Skill name '{name}' does not match directory name '{skill_dir.name}'"
            )

    # 2. Description validation
    desc = data.get("description", "")
    if not isinstance(desc, str) or not desc:
        errors.append("Frontmatter missing required 'description' field")
    else:
        if len(desc) > 1024:
            errors.append(f"Description exceeds 1024 chars: {len(desc)}")
        if len(desc) < 40:
            warnings.append("Description is very short (<40 chars); may hurt triggering accuracy")

    # 3. Compatibility length check if present
    compat = data.get("compatibility", "")
    if isinstance(compat, str) and len(compat) > 500:
        errors.append(f"Compatibility field exceeds 500 chars: {len(compat)}")

    # 4. Required sections
    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"SKILL.md missing required section: {section}")

    # 5. Internal relative markdown links check across all .md files
    md_files = list(skill_dir.rglob("*.md"))
    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        # Find markdown links [label](target) excluding http/https/mailto/anchors
        for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
            target = match.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "file://")):
                continue
            resolved = (md_file.parent / target).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken relative link in {md_file.relative_to(skill_dir)}: '{target}'"
                )

    # 6. CSV validation in assets/
    assets_dir = skill_dir / "assets"
    if assets_dir.is_dir():
        for csv_file in assets_dir.glob("*.csv"):
            with csv_file.open("r", encoding="utf-8", newline="") as f:
                reader = list(csv.reader(f))
                if not reader:
                    errors.append(f"Empty CSV asset: {csv_file.name}")
                else:
                    header_len = len(reader[0])
                    for idx, row in enumerate(reader[1:], start=2):
                        if len(row) != header_len:
                            errors.append(
                                f"CSV column mismatch in {csv_file.name} line {idx}: expected {header_len}, got {len(row)}"
                            )

    # 7. Secret & credential scan across all text files
    for path in skill_dir.rglob("*"):
        if path.is_file() and path.suffix in {".md", ".csv", ".txt", ".json", ".py", ".yaml", ".yml"}:
            txt = path.read_text(encoding="utf-8", errors="ignore")
            for pattern, label in SECRET_PATTERNS:
                if re.search(pattern, txt):
                    errors.append(f"Security scan hit ({label}) in {path.relative_to(skill_dir)}")

    print(f"=== KaryaPilot Skill Validator: {skill_dir.name} ===")
    print(f"Files scanned: {len(list(skill_dir.rglob('*')))} | Markdown files: {len(md_files)}")
    if warnings:
        print(f"Warnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")
    if errors:
        print(f"Errors ({len(errors)}):")
        for e in errors:
            print(f"  [FAIL] {e}")
        return 1

    print("Status: PASS (0 errors)")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/validate_skill.py <path-to-skill-dir>")
        sys.exit(2)
    sys.exit(validate_skill(Path(sys.argv[1]).resolve()))
