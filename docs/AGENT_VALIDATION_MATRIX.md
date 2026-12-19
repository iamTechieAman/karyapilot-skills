# Agent Configuration and Skill Support Matrix

**Review:** 19 December 2026  
**Scope:** 13 workspace agent definition files under `.agents/agents/`. PromptFoundry is an additional skill package and is linked to the orchestrator, skill architect and technical writer.

## What PASS means

The repository quality workflow parses and validates every agent's YAML frontmatter, name, description, allowed tool contract, model/command policy and referenced skill folders. The added `scripts/test_agent_catalog.py` independently repeats key checks and ensures every agent references at least one real skill package.

**PASS = static configuration and skill-link tests passed. It does not mean the LLM agent was launched, behaviorally tested, or proven compatible with every runtime.** Live execution must be recorded separately for each host, model/version and workflow.

## Agent matrix

| Workspace agent | Intended responsibility | Linked skill packages | Static configuration test |
|---|---|---|---|
| accessibility-reviewer | Accessibility, inclusive language, assistive use and output usability | Agent Interop | STATIC CHECK INCLUDED; current follow-up CI pending |
| customer-discovery | User interviews, workflow evidence and demand validation planning | EvidenceBrief | PASS after CI |
| data-governance-reviewer | Data minimization, privacy boundary and governance review | ProofLoop, Agent Interop | PASS after CI |
| domain-researcher | Standards, official sources and jurisdiction-specific research | EvidenceBrief | PASS after CI |
| karyapilot-orchestrator | Coordinates the full product-factory lifecycle | ProofLoop, EvidenceBrief, InvoiceBridge AP, SupplyChain Signal, Agent Interop | PASS after CI |
| market-intelligence | Competitor, market and substitute research | EvidenceBrief | PASS after CI |
| problem-miner | Converts observed pain into testable problems | EvidenceBrief | PASS after CI |
| product-strategist | Prioritizes product opportunities and kill criteria | EvidenceBrief | PASS after CI |
| qa-evaluator | Independent package, helper, behavioral and runtime test evaluation | ProofLoop, EvidenceBrief, InvoiceBridge AP, SupplyChain Signal | PASS after CI |
| release-growth-auditor | Release package, licensing, listing and ethical distribution audit | EvidenceBrief, Agent Interop | PASS after CI |
| security-redteam | Prompt injection, permissions, data leakage and side-effect review | ProofLoop | PASS after CI |
| skill-architect | Designs portable skills and runtime adapters | Agent Interop, ProofLoop | PASS after CI |
| technical-writer | Documentation, examples, onboarding and evidence clarity | EvidenceBrief, Agent Interop | PASS after CI |

## Package-level status

| Skill package | Static repository/package validation | Deterministic helper tests | LLM behavior tests |
|---|---|---|---|
| ProofLoop | PASS | No dedicated deterministic helper suite | NOT RUN — 21 scenarios documented |
| EvidenceBrief | PASS | No dedicated deterministic helper suite | NOT RUN — 18 scenarios documented |
| InvoiceBridge AP | PASS | PASS — 26 tests | NOT RUN in target AI runtimes |
| SupplyChain Signal | PASS | PASS — 27 tests | NOT RUN in target AI runtimes |
| TenderLens India | PASS | Historical checks only | New runtime behavior NOT RUN; historical Antigravity evidence dated 2 December 2026 |
| Agent Interop | PASS | No dedicated deterministic helper suite | NOT RUN — 15 scenarios documented |
| PromptFoundry | PASS — static/package validation in CI run #29 | Prompt catalogue tested separately | NOT RUN — 15 scenarios documented |

## Runtime support status

- **Agent Skills format:** canonical portable package format used by the repository.
- **Claude Code:** installation adapter instructions documented in [Claude Skills Guide](CLAUDE_SKILLS_GUIDE.md); this repository's agent definitions and prompts are not thereby live-tested in Claude Code.
- **Claude.ai / Claude API:** official custom-skill surfaces documented; account, plan, API and tool prerequisites vary.
- **Antigravity, Cursor, Codex, ChatGPT and other clients:** do not mark LIVE-TESTED without a named environment and recorded smoke test.
- **MCP:** a skill folder is not itself an MCP server. Any tool integration requires a separate server/adapter and permission review.

## Evidence required to upgrade a status to LIVE-TESTED

Record the agent/skill version, product and exact client version, model/provider, OS, fixture hash, test ID, date, actual tool capabilities exposed, observed output, negative test, run evidence and known limitations. A static parser, README statement or vendor's generic format support is not a live behavior test.


## Follow-up status

PromptFoundry is the seventh skill package in the follow-up branch. Three agents—karyapilot-orchestrator, skill-architect and technical-writer—reference it for orchestration, prompt design and documentation work. The follow-up CI suite statically validates those links; the 4-group agent configuration suite passed on PR #3 head. This does not mean those three agents have run PromptFoundry or that any Claude/Antigravity runtime behavior has been live-tested.

