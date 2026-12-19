# Antigravity custom-agent compatibility note

**Checked:** 19 December 2026  
**Primary reference:** [Google Antigravity — Custom subagents](https://antigravity.google/docs/subagents/)

## Discovery layout

Workspace custom agents are discovered from `.agents/agents/<name>.md` or `.agents/agents/<name>/agent.md`. The Foundry uses the flat `<name>.md` layout, which Antigravity scans one level deep.

## Frontmatter and tool allowlists

The current custom-agent documentation describes fields including `name`, `description`, `tools`, `mainAgent`, `subagent`, `model`, `commandExecutionPolicy`, `skills`, `plugins`, `rules`, `agents`, `hooks`, and `mcpServers`. The Foundry validates the subset it uses.

The role files use explicit allowlists drawn from documented tool names: `read_file`, `write_file`, `run_command`, `search_web`, and `send_message`. Research agents receive `search_web`; only the orchestrator and skill architect receive `write_file`; command execution remains sandboxed and limited to the roles that need it. Read-only reviewers receive only file reading and parent communication.

Antigravity warns that unknown or misspelled tool names may hang subagent execution. Any future tool addition must be checked against current official documentation before it is added to both agent frontmatter and the validator allowlist.

## Skill linking

Antigravity supports a `skills` list in custom-agent frontmatter. Paths are relative to the directory containing the agent Markdown file. Selected Foundry agents link to sibling skills using `../skills/<skill-name>`. The repository validator checks that each configured path resolves.

## Execution safety

- The orchestrator is the only `mainAgent`; specialist workers are `mainAgent: false` and `subagent: true`.
- File-writing permission is limited to the orchestrator and the skill architect; the latter is assigned a single product directory by the orchestrator.
- Shell-capable roles use `commandExecutionPolicy: sandbox`.
- Research, security, data-governance, accessibility, technical-writing, and release-review roles are read-only unless a task is explicitly reassigned by the owner.
- No workspace agent may publish marketplace listings, change licensing, send external communications, or perform financial/irreversible actions without owner approval.

## Verification boundary

This is a static compatibility check against the published schema and documented tool names, not a live Antigravity runtime test. No agent is marked runtime-verified until loaded and exercised in Antigravity.
