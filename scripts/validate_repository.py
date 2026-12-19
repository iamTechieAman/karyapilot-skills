#!/usr/bin/env python3
"""KaryaPilot repository-wide static validator. Does not test model behavior."""
from __future__ import annotations
import argparse, re, sys
try:
    import yaml
except ImportError:
    yaml = None
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SECRET_PATTERNS = [
    (re.compile(r"(?i)\bsk-[A-Za-z0-9_-]{24,}\b"), "possible API secret"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"), "possible GitHub token"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "possible AWS access key"),
    (re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"), "private key block"),
]
AGENT_ALLOWED_FIELDS = {
    'name', 'description', 'tools', 'excludeDefaultComponents', 'mainAgent',
    'subagent', 'model', 'commandExecutionPolicy', 'permissionMode', 'mcpServers',
    'skills', 'plugins', 'rules', 'agents', 'hooks',
}
AGENT_ALLOWED_TOOLS = {'read_file', 'write_file', 'run_command', 'search_web', 'send_message'}
AGENT_MODELS = {'inherit', 'flash', 'pro'}
AGENT_COMMAND_POLICIES = {'off', 'auto', 'eager', 'sandbox'}
REQUIRED = ["## Purpose", "## When to Use", "## When Not to Use", "## Required Inputs", "## Optional Inputs", "## Workflow", "## Analysis Rules", "## Output Format", "## Error Handling", "## Security and Privacy", "## Limitations", "## Examples"]

def parse_frontmatter(text: str):
    if not text.startswith('---\n'):
        raise ValueError('file must begin with YAML frontmatter')
    end = text.find('\n---\n', 4)
    if end < 0:
        raise ValueError('closing frontmatter delimiter missing')
    if yaml is None:
        raise ValueError('PyYAML is required for strict frontmatter validation; install requirements-dev.txt')
    fields = yaml.safe_load(text[4:end]) or {}
    if not isinstance(fields, dict):
        raise ValueError('frontmatter must be a YAML mapping')
    return fields, text[end+5:]

def validate_skill(folder: Path):
    errs=[]; warns=[]
    skill=folder/'SKILL.md'
    if not skill.is_file(): return [f'{folder}: missing SKILL.md'], warns
    try: fm, body = parse_frontmatter(skill.read_text(encoding='utf-8'))
    except Exception as e: return [f'{skill}: {e}'], warns
    name=fm.get('name',''); desc=fm.get('description','')
    if not isinstance(name,str) or not name: errs.append(f'{skill}: name missing')
    elif len(name)>64 or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name): errs.append(f'{skill}: invalid name {name!r}')
    if name != folder.name: errs.append(f'{skill}: name {name!r} does not match folder {folder.name!r}')
    if not isinstance(desc,str) or not desc or len(desc)>1024: errs.append(f'{skill}: description missing or >1024 chars')
    compat=fm.get('compatibility','')
    if isinstance(compat,str) and len(compat)>500: errs.append(f'{skill}: compatibility >500 chars')
    for heading in REQUIRED:
        if heading not in body: errs.append(f'{skill}: missing heading {heading}')
    for md in folder.rglob('*.md'):
        txt=md.read_text(encoding='utf-8')
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', txt):
            target=target.split('#',1)[0].strip()
            if not target or target.startswith(('http://','https://','mailto:','file://')): continue
            if not (md.parent/target).resolve().exists(): errs.append(f'{md}: broken link {target!r}')
    testcases=folder/'tests'/'test-cases.md'
    if testcases.exists():
        count=len(re.findall(r'^\|\s*(?:[A-Z]{2,}-)?\d{2,3}\s*\|', testcases.read_text(encoding='utf-8'), re.M))
        if count < 8: warns.append(f'{folder}: only {count} listed test scenarios')
    else: warns.append(f'{folder}: no tests/test-cases.md')
    for p in folder.rglob('*'):
        if p.is_file() and p.suffix.lower() in {'.md','.txt','.csv','.json','.yaml','.yml','.py','.toml'}:
            content=p.read_text(encoding='utf-8', errors='ignore')
            for rx,label in SECRET_PATTERNS:
                if rx.search(content): errs.append(f'{p}: {label}')
    return errs,warns

def validate_agents(root: Path):
    errors=[]; agents_dir=root/'.agents'/'agents'
    if not agents_dir.is_dir(): return [f'missing custom agents directory: {agents_dir}']
    for file in sorted(agents_dir.glob('*.md')):
        try: fm,_=parse_frontmatter(file.read_text(encoding='utf-8'))
        except Exception as e:
            errors.append(f'{file}: invalid frontmatter: {e}'); continue
        if not isinstance(fm.get('name'),str) or not fm.get('name'): errors.append(f'{file}: agent name required')
        if not isinstance(fm.get('description'),str) or not fm.get('description'): errors.append(f'{file}: agent description required')
        agent_name=fm.get('name')
        if not isinstance(agent_name,str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',agent_name): errors.append(f'{file}: invalid agent name {agent_name!r}')
        elif agent_name != file.stem: errors.append(f'{file}: agent name {agent_name!r} does not match filename {file.stem!r}')
        unknown_fields=set(fm)-AGENT_ALLOWED_FIELDS
        if unknown_fields: errors.append(f'{file}: unknown/unreviewed Antigravity frontmatter fields {sorted(unknown_fields)}')
        for flag in ('mainAgent','subagent','excludeDefaultComponents'):
            if flag in fm and not isinstance(fm[flag],bool): errors.append(f'{file}: {flag} must be a YAML boolean')
        if 'model' in fm and fm['model'] not in AGENT_MODELS: errors.append(f'{file}: model must be one of {sorted(AGENT_MODELS)}')
        if 'commandExecutionPolicy' in fm and fm['commandExecutionPolicy'] not in AGENT_COMMAND_POLICIES: errors.append(f'{file}: invalid commandExecutionPolicy {fm["commandExecutionPolicy"]!r}')
        if 'skills' in fm:
            linked=fm['skills']
            if not isinstance(linked,list) or not all(isinstance(x,str) for x in linked): errors.append(f'{file}: skills must be a YAML list of path strings')
            else:
                for item in linked:
                    if item.startswith(('http://','https://','/')): errors.append(f'{file}: linked skill path must be repository-relative: {item!r}')
                    elif not (file.parent/item).resolve().is_dir(): errors.append(f'{file}: linked skill path does not exist: {item!r}')
        if 'tools' in fm:
            tools=fm['tools']
            if not isinstance(tools,list) or not all(isinstance(x,str) for x in tools): errors.append(f'{file}: tools must be a YAML list of strings')
            else:
                unknown=set(tools)-AGENT_ALLOWED_TOOLS
                if unknown: errors.append(f'{file}: unknown/unreviewed tools {sorted(unknown)}')
    return errors

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',type=Path,default=ROOT)
    args=ap.parse_args(); root=args.root.resolve(); base=root/'.agents'/'skills'
    if not base.is_dir(): print(f'ERROR: skills directory missing: {base}'); return 2
    skills=sorted(p for p in base.iterdir() if p.is_dir())
    errors=[]; warnings=[]
    for skill in skills:
        e,w=validate_skill(skill); errors.extend(e); warnings.extend(w)
        print(f"{'FAIL' if e else 'PASS'}  {skill.name}")
    errors.extend(validate_agents(root))
    agent_count=len(list((root/'.agents'/'agents').glob('*.md')))
    print(f'\nSkills checked: {len(skills)} | Agent files checked: {agent_count} | Errors: {len(errors)} | Warnings: {len(warnings)}')
    for w in warnings: print('WARN:',w)
    for e in errors: print('ERROR:',e)
    for required in (root/'README.md',root/'LICENSE',root/'CHANGELOG.md'):
        if not required.exists(): warnings.append(f'missing repository file: {required.name}')
    return 1 if errors else 0

if __name__ == '__main__': sys.exit(main())
