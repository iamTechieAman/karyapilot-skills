# Claude Skills and Cross-Agent Installation Guide

**Last reviewed:** 19 December 2026  
**Canonical skill source:** `.agents/skills/<skill-name>/SKILL.md`

This repository uses the open Agent Skills folder format for portable workflows. Claude supports custom skills, but a common format does not mean every KaryaPilot skill or workspace-agent definition has been live-tested in Claude.

## Claude Code — project installation

1. Clone the KaryaPilot repository.
2. Copy the selected skill directory, preserving its full folder structure, into your project's `.claude/skills/` directory.
3. Keep `SKILL.md`, `references/`, `assets/`, tests and scripts together when present.
4. Open Claude Code in that project and confirm the skill appears/discovers when its description matches the task.
5. Run a synthetic happy-path case and a negative/missing-capability case.
6. Record the exact Claude Code version, model, OS, date and observed result before calling it LIVE-TESTED.

Example:

```bash
mkdir -p .claude/skills
cp -R .agents/skills/evidencebrief .claude/skills/evidencebrief
```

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
