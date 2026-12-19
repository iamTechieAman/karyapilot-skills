# Antigravity custom-agent compatibility note

**Checked:** 19 December 2026  
**Primary reference:** https://antigravity.google/docs/subagents/

## Discovery layout

Workspace custom agents are discovered from .agents/agents/<name>.md or .agents/agents/<name>/agent.md. The Foundry uses the flat <name>.md layout.

## Frontmatter and tools

The current custom-agent documentation describes fields including name, description, tools, mainAgent, subagent, model, commandExecutionPolicy, skills, plugins, rules, agents, hooks and mcpServers. The Foundry validates the subset it uses.

The role files use explicit allowlists drawn from documented tool names: read_file, edit_file, write_file, run_command, search_web and send_message. Research agents receive search_web; only the orchestrator and skill architect receive write_file; command-capable roles use sandboxed run_command. Read-only reviewers receive file reading and parent communication.

Unknown or misspelled tool names can prevent subagent execution. Any future tool addition must be checked against the official documentation before adding it to both agent frontmatter and validator allowlists.

## Skill linking

Antigravity supports a skills list in custom-agent frontmatter. Paths are relative to the directory containing the agent Markdown file. The repository validator checks that each configured path resolves.

## Execution safety

- The orchestrator is the only mainAgent; specialist workers use mainAgent: false and subagent: true.
- File-writing permission is limited to the orchestrator and skill architect.
- Shell-capable roles use commandExecutionPolicy: sandbox.
- Research, security, data-governance, accessibility, technical-writing and release-review roles are read-only unless specifically reassigned.
- No workspace agent may publish listings, change licensing, send external communications, or perform financial/irreversible actions without owner approval.

## Verification boundary

This is a static schema/tool-name review, not a live Antigravity runtime test. No agent is runtime-verified until loaded and exercised in Antigravity.
