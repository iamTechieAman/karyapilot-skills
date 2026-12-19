# KaryaPilot Market Research Update

**Access date:** 2026-12-19  
**Scope:** Agent reliability/governance and source-verifiable research workflows.  
**Method:** Public-source desk research. This is not an exhaustive global market census or customer validation.

## Evidence signals

1. **Deloitte, 12 August 2026 — agentic readiness:** Its survey reports only 15% of surveyed organizations had scaled, orchestrated, multi-agent adoption. It reports 72% citing lack of unified, accessible data, 70% citing difficulty trusting/governing agents, and 67% citing integration cost/complexity. These are survey responses, not a universal census. Source: https://www.deloitte.com/us/en/about/press-room/deloitte-survey-examines-ai-readiness-agentic-ai-success.html
2. **Grant Thornton, 2026 AI Impact Survey — proof/governance gap:** The page describes a survey of 950 C-suite and senior business leaders; 78% lacked strong confidence they could pass an independent AI governance audit within 90 days. The result is a survey finding and should be attributed to Grant Thornton. Source: https://www.grantthornton.com/services/advisory-services/artificial-intelligence/2026-ai-impact-survey
3. **SnapLogic / 3GEM, 2026 Agentic Enterprise Readiness Index:** Fieldwork ran 21 July–4 August 2026 among 1,000 IT decision-makers in the US, UK and Germany. The report scores value realization at 48 vs. governance/trust at 88, reports 54% abandoning agent projects due to unclear business value, and 36% investing faster than their ability to govern/operationalize. This vendor-commissioned study is not a global census. Source: https://www.snaplogic.com/resources/research/agentic-enterprise-readiness-index
4. **Google Open Source Blog, 11 November 2026 — standards maturity:** Google describes Agent Skills and MCP being co-maintained under the Linux Foundation's Agentic AI Foundation. The article says packaging, discovery, naming conflicts and versioning remain areas of work. Source: https://opensource.googleblog.com/2026/11/scaling-ai-agents-open-standards-mcp-aaif.html
5. **Official Agent Skills specification:** A skill is a directory with a required SKILL.md, YAML frontmatter, bounded name/description fields, and optional references/scripts/assets. Source: https://agentskills.io/specification
6. **Antigravity official docs:** Custom workspace agents can be placed in `.agents/agents/<name>.md`; docs describe frontmatter fields, discovery and tool allowlists. Source: https://antigravity.google/docs/subagents/

## Product implication

ProofLoop targets the gap between agent adoption and provable operational reliability and value: source/evidence traceability, tool permissions, prompt injection, unsafe side effects, privacy boundaries, failure recovery, regression evidence, human correction rates, cost per successful task, and baseline-to-outcome measurement. The product must not promise certification or complete security assurance.

EvidenceBrief addresses the upstream evidence problem: claim decomposition, source quality, date/version tracking, contradiction handling, and citation audit. It complements ProofLoop but does not replace formal fact-checking or expert judgment.

## Alternatives and competitive context

| Alternative class | Examples / evidence to inspect | KaryaPilot differentiation hypothesis | Risk |
|---|---|---|---|
| Agent evaluation platforms | LangSmith, Braintrust, Arize Phoenix, OpenAI eval tooling; verify current features and pricing from official docs before making claims | Portable skill-based audit workflow for prompt, permission, evidence and manual review contexts | Mature platforms may already solve test tracking; avoid rebuilding them |
| AI governance platforms | Credo AI, Holistic AI, IBM watsonx.governance; inspect current capabilities and regional scope | Lightweight evidence pack for individual skill/agent packages | Enterprise buyers may require integrations, policies and compliance evidence beyond a skill |
| Security frameworks / scanners | OWASP GenAI Security Project, NIST AI RMF, provider red-team tools | Convert broad controls into agent-specific operational checks and regression scenarios | Frameworks are not a turnkey product; must avoid implying compliance |
| Research assistants | Perplexity, Elicit, Consensus, NotebookLM and citation verification utilities | Portable claim-ledger and source-audit workflow across user-provided material and web research | Heavy competition and user expectations for live search, citation validation and export |

This table identifies competitor classes and research targets, not a verified feature/pricing comparison. Verify each product's latest official documentation and regional availability before publication.

## Unresolved validation questions

- Which buyer owns budget: AI platform team, security, risk/compliance, developer productivity, or operations?
- Do small teams prefer a skill package, a CLI, an MCP server, or hosted evaluation dashboard?
- What evidence formats are accepted in procurement and internal risk reviews?
- What is the acceptable false-positive rate and reviewer time per audit?
- What is the smallest paid pilot that proves recurring value?

## Decision

`BUILD + DISCOVER`: continue ProofLoop and EvidenceBrief as pilotable product packages, but do not claim market validation until at least 8–12 target-user interviews across 2–3 segments and 2–3 observed workflow pilots are completed by the owner/team.

## Additional source notes

- SnapLogic/3GEM survey methodology: the page states fieldwork occurred 21 July–4 August 2026 among 1,000 IT decision-makers in the US, UK and Germany; page accessed 2026-12-19.
- Agent Skills format reference: https://agentskills.io/specification — accessed 2026-12-19. It defines a skill folder with required SKILL.md, YAML frontmatter, name/description limits and optional references/scripts/assets.
- Antigravity custom agents: https://antigravity.google/docs/subagents/ — accessed 2026-12-19. It documents workspace discovery at `.agents/agents/`, YAML frontmatter, tool allowlists and supported execution policy fields.
- MCP Skills extension overview: https://skills.extensions.modelcontextprotocol.io/ — accessed 2026-12-19. It states that MCP-hosted skills conform to the Agent Skills format and remain directories containing SKILL.md and optional supporting files.
