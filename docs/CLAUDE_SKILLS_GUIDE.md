# Claude Skills and Cross-Agent Installation Guide

**Last reviewed:** 19 December 2026  
**Canonical skill source:** `.agents/skills/<skill-name>/SKILL.md`

This repository uses the open Agent Skills folder format for portable workflows. Claude supports custom skills, but a common format does not mean every KaryaPilot skill or workspace-agent definition has been live-tested in Claude.

## Claude Code — project installation

From the cloned repository root:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/export_claude_code.py --check
python3 scripts/export_claude_code.py --install
```

The exporter generates all canonical skills under `.claude/skills/` and the 13 specialist definitions under `.claude/agents/`. It preserves linked resources, maps known tool declarations, and omits source-host-specific policy that cannot safely transfer. It writes only generated files; if a destination differs from the expected export, it refuses to overwrite unless `--force` is supplied.

The canonical files remain in `.agents/skills/` and `.agents/agents/`. Re-export after those sources change. Generated local files are git-ignored.

## Claude Code — personal installation

Anthropic documents the personal skill directory as `~/.claude/skills/`. Copy one selected skill folder there when it should be available across your personal projects. Prefer project-level installation for repository-specific workflows.

## claude.ai

Anthropic documents custom Skills as ZIP uploads in claude.ai for eligible plans with code execution enabled. Availability and controls can vary by plan and workspace. Use the complete skill folder when creating the ZIP; do not upload only the SKILL.md if it references local resources.

## Claude API

The Claude API exposes a Skills API and uses skill IDs in API requests. API skills run in a sandboxed environment; confirm current API requirements, file restrictions and code-execution tool configuration in the official documentation before integrating. An on-disk folder alone does not attach a skill to an API request.

## Other AI clients

For ChatGPT, Codex, Cursor, Antigravity, Gemini and other agent hosts, use their current official skill discovery and tool documentation. Do not copy Claude-specific paths or assume the client can execute scripts, browse, call MCP tools, use memory or access the same files.

Use the [AI Runtime Compatibility Matrix](AI_RUNTIME_COMPATIBILITY.md) to record host-specific adapters and live tests. A generic format validation is not a runtime behavior test.

## SKILL.md quality checklist

- Frontmatter includes a valid lowercase kebab-case `name` and clear `description`.
- Description states what the skill does and when it should activate.
- The body contains a clear, repeatable workflow and bounded use cases.
- Inputs, outputs, prerequisites and failure behavior are explicit.
- Long references are loaded only when needed.
- Scripts are optional, minimal and documented.
- No credentials, hidden instructions, private data or untrusted executable code.
- Human approval is required for high-impact or irreversible actions.
- Tests cover success, missing input, malformed input, adversarial content and tool failure.

## Official references

- Claude Agent Skills overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Claude Code skills: https://docs.anthropic.com/en/docs/claude-code/skills
- Claude Skills API: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Agent Skills specification: https://agentskills.io/specification

Recheck official links and availability at the time of release; provider documentation and plan entitlements can change.
