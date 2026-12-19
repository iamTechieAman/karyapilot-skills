# AI Runtime and Technology Compatibility

## Compatibility principle

KaryaPilot uses the portable Agent Skills directory format as its canonical workflow package. Vendor-specific agents, manifests, tools and connectors belong in optional adapters. The core skill must state its requirements and must not imply that every AI system exposes the same file tools, web access, context window, model, browser, memory, plugin system or execution permissions.

A common SKILL.md structure is a portability aid—not a certification or guarantee of identical execution.

## Current runtime evidence

| Runtime / host | Repository-level evidence |
|---|---|
| Agent Skills open format | Used as the portable package structure |
| Google Antigravity | Workspace specialist-agent definitions included; TenderLens has historical synthetic live-test evidence; new skills not live-tested here |
| Claude Code | Static export tooling covers all canonical skill packages and 13 workspace agents; CI checks export structure. Live workflow execution NOT TESTED |
| Cursor | Not live-tested for this portfolio |
| OpenAI Codex | Not live-tested for this portfolio |
| ChatGPT | Not live-tested for this portfolio |
| MCP-compatible hosts | A skill directory is not itself an MCP server; a separate MCP server/adapter is required for tool integrations |
| Other providers and local models | No universal execution contract |

## Claude-specific installation note

For Claude Code, Anthropic documents project-level custom skills in `.claude/skills/` and personal skills in `~/.claude/skills/`. claude.ai supports custom skill ZIP uploads on eligible plans with code execution enabled; Claude API skills use API-managed skill IDs and the documented execution container. These are different product surfaces with different setup requirements.

KaryaPilot's [Claude Skills Guide](CLAUDE_SKILLS_GUIDE.md) explains the installation process. Documentation coverage is not live compatibility evidence: a KaryaPilot skill/client pair remains NOT LIVE-TESTED until that exact workflow is run and recorded.

## Claude Code project export

Run from the repository root:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/export_claude_code.py --check
python3 scripts/export_claude_code.py --install
```

The exporter creates local `.claude/skills/` and `.claude/agents/` files from canonical `.agents/` sources. It does not upload skills to claude.ai or the Claude API, and it does not launch a live Claude runtime. See [Claude Skills Guide](CLAUDE_SKILLS_GUIDE.md).

## Portable-core rules

1. Keep the task workflow, required inputs, outputs, safety rules and failure handling in SKILL.md.
2. Move long schemas, source material and detailed protocols into references/.
3. Keep reusable templates and synthetic sample data in assets/.
4. Put deterministic local helpers in scripts/; document language/runtime prerequisites.
5. Store positive, negative, malformed, adversarial and failure tests in tests/.
6. Detect capabilities before use; do not assume file, browser, shell, memory or MCP tools exist.
7. Provide a no-network/manual fallback wherever practical.
8. Keep provider-specific prompts and manifests in clearly named adapters.
9. Never copy credentials, customer data or provider-specific secrets into portable packages.
10. Record runtime, version, model/provider, OS, fixture, execution date and observed result for every compatibility test.

## Technology coverage

The factory welcomes skills and adapters for Python, JavaScript/TypeScript, Java, C#, Go, Rust, PHP, Ruby, Swift, Kotlin, C/C++, SQL, shell and other technologies. The same principle applies to cloud providers, operating systems, databases, web frameworks, mobile stacks, embedded/IoT platforms, data platforms, CI/CD systems, security tools, robotics and scientific software.

A technology is not supported merely because it appears in the roadmap. Support must be tied to a specific skill version, runtime and test.

## Adapter acceptance checklist

- Exact host name and version.
- Supported skill discovery location and manifest.
- Tool/API capability mapping and permission boundaries.
- File handling and size limits.
- Network and credential behavior.
- Human confirmation for side-effecting actions.
- Context/token constraints and model/provider assumptions.
- A smoke test with synthetic inputs.
- A negative test proving unsupported capabilities fail safely.
- A dated compatibility result and known limitations.

## Standards and documentation

Check current official documentation before adding an adapter:
- Agent Skills specification: https://agentskills.io/specification
- Antigravity documentation: https://antigravity.google/docs/
- Model Context Protocol: https://modelcontextprotocol.io/
- Each target AI vendor's own skill, tool and security documentation.

A standard may evolve. Review its current version and migration implications during release review.
