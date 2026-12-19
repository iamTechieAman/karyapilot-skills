# KaryaPilot Labs — Free, Open AI Skills for Real Work

[![Quality CI](https://github.com/iamTechieAman/karyapilot-skills/actions/workflows/skill-quality.yml/badge.svg)](https://github.com/iamTechieAman/karyapilot-skills/actions/workflows/skill-quality.yml)
[![CodeQL](https://github.com/iamTechieAman/karyapilot-skills/actions/workflows/codeql.yml/badge.svg)](https://github.com/iamTechieAman/karyapilot-skills/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Sponsor](https://img.shields.io/badge/Sponsor-KaryaPilot-pink.svg)](https://github.com/sponsors/iamTechieAman)
![Skill folders](https://img.shields.io/badge/Skill_Folders-7-blue)
![Prompt templates](https://img.shields.io/badge/Prompt_Templates-112-blue)
![Skill blueprints](https://img.shields.io/badge/Skill_Blueprints-112-blue)
![Runtime coverage](https://img.shields.io/badge/Runtime_coverage-not_universally_tested-orange)

**Free to use. Open to improve. Built for people, every industry, every technology, and a changing AI ecosystem.**

KaryaPilot Labs is a community-driven collection and product factory for portable AI Agent Skills. We turn repeatable real-world work into workflows with clear inputs, traceable evidence, deterministic checks where possible, human approval boundaries, and honest limitations.

## Our promise

- **Free:** every skill and repository artifact is available without a purchase, paid tier, per-install fee, or sponsor requirement.
- **Open source:** repository content is released under the MIT License unless a file contains an explicit third-party notice.
- **Open contribution:** developers, domain experts, researchers, translators, testers, designers, educators, and users can propose changes.
- **Global by design:** products are not limited to India. Region-specific rule packs remain separate and dated rather than silently applying one country's rules worldwide.
- **Technology neutral:** skills should work with the host's actual capabilities, not depend on one model vendor, programming language, cloud, framework, database, or operating system unless the product explicitly requires it.
- **AI ecosystem aware:** the core uses the open Agent Skills format. Runtime-specific adapters and compatibility claims are maintained separately and are only marked tested after real execution.
- **Human accountable:** high-impact, financial, legal, medical, safety-critical, destructive, and external actions keep clear human approval gates.

Optional sponsorship helps maintainers pay for research, testing, infrastructure, and community work. **Sponsorship never unlocks features, faster support, special skills, or preferential product access.**

> Third-party costs are not covered by this repository. A user may still incur their own model/API, hosting, storage, or software-provider charges. KaryaPilot does not provide paid hosted execution through this repository.

## Start here

1. Choose a skill from the portfolio below.
2. Read its SKILL.md, README, input/output contract, safety boundaries, and test status.
3. Install the skill folder into a compatible agent's skill directory.
4. Run it first with the included synthetic sample.
5. Report issues with a safe reproduction; never upload private customer data or credentials.

## Repository navigation

| Need | Start here |
|---|---|
| First-time use | [Installation](INSTALLATION.md) |
| Contribute or open a PR | [Contribution guide](CONTRIBUTING.md) · [PR template](.github/pull_request_template.md) |
| Report a bug or propose a product | [Issue forms](.github/ISSUE_TEMPLATE/) |
| Security disclosure | [Security policy](SECURITY.md) |
| Community standards | [Code of Conduct](CODE_OF_CONDUCT.md) |
| Product lifecycle and QA | [Factory operating system](docs/FACTORY_OPERATING_SYSTEM.md) · [Quality gates](docs/FACTORY_QUALITY_GATES.md) |
| Global domains and runtime support | [Domain taxonomy](docs/GLOBAL_DOMAIN_TAXONOMY.md) · [Runtime compatibility](docs/AI_RUNTIME_COMPATIBILITY.md) |
| Releases and verification | [Release readiness](docs/RELEASE_READINESS_2026-12-19.md) · [Build report](BUILD_REPORT_2026-12-19.md) |
| Repository governance | [Repository map](docs/REPOSITORY_MAP.md) · [Agent validation matrix](docs/AGENT_VALIDATION_MATRIX.md) · [Branch protection runbook](docs/GITHUB_BRANCH_PROTECTION_AND_SECURITY.md) |
| Prompt and skill catalogues | [112 prompt templates](prompt-library/README.md) · [112 skill blueprints](catalog/README.md) · [Growth strategy](docs/PROMPT_AND_SKILL_CATALOG_STRATEGY.md) |

## Skills, prompts and AI capability library

- [Claude Skills installation guide](docs/CLAUDE_SKILLS_GUIDE.md) — install portable skill folders in Claude Code and understand claude.ai/API requirements.
- [Agent validation matrix](docs/AGENT_VALIDATION_MATRIX.md) — configuration-test scope and runtime evidence for all 13 workspace agents.
- [AI intelligence playbook](docs/AI_INTELLIGENCE_PLAYBOOK.md) — how context, evidence, tools, validation and human judgement improve AI task performance.
- [Fieldwise Prompt Library](prompt-library/README.md) — **112 original prompt templates** spanning 28 professional domains.
- [Global Skill Blueprint Registry](catalog/README.md) — **112 skill blueprints** across the same 28 domains; these are proposals, not shipped skills.
- [Prompt dataset](prompt-library/prompts.json) · [Skill blueprint dataset](catalog/skill-blueprints.json).

The current library is a curated starting collection, not 100,000 complete, tested skills. New work is accepted when it has distinct purpose, source/license hygiene, safety boundaries and tests.

## Current skill portfolio

All packages are free and open. Development status means the package is available for evaluation and contributions; it does not imply production certification or live compatibility with every AI client.

| Skill | Domain | Scope | Status |
|---|---|---|---|
| [ProofLoop](.agents/skills/proofloop-agent-auditor/) | AI engineering and safety | Evidence, prompt injection, tool permissions, privacy, reliability and regression audit | Development; behavioral suite not yet executed |
| [EvidenceBrief](.agents/skills/evidencebrief/) | Research and knowledge work | Claims, sources, dates, contradictions and uncertainty | Development; behavioral suite not yet executed |
| [InvoiceBridge AP](.agents/skills/invoicebridge-ap/) | Finance operations | Invoice/PO/receipt/payment evidence reconciliation; no payment execution | Development; 26 deterministic helper tests passed; AI behavior not run |
| [SupplyChain Signal](.agents/skills/supplychain-signal/) | Procurement, manufacturing and logistics | PO/ASN/shipment/GRN reconciliation; no live carrier tracking or ERP writes | Development; 27 deterministic helper tests passed; AI behavior not run |
| [TenderLens India](.agents/skills/tenderlens-india/) | Public procurement — India region pack | Indian tender, corrigendum, bid evidence and eligibility analysis | Regional skill; historical Antigravity test evidence dated 2026-12-02 |
| [Agent Interop](.agents/skills/agent-interop/) | AI tooling and interoperability | Skill portability, runtime capability mapping, adapter design and compatibility evidence | Development; behavioral suite not yet executed |
| [PromptFoundry](.agents/skills/promptfoundry/) | Prompt engineering and evaluation | Human-centred prompts, structured task contracts, safety and evaluation plans | Development; runtime behavior not yet executed |

## Latest completed CI verification

**Current main commit:** `f7adbf95ff0a51f2b53b07b740c62a1d479047ee` · **19 December 2026**

- **Main-push Quality CI: PASS** — [run #34](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486546424).
- **Main-push CodeQL analysis: PASS** — [run #32](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486546441).
- The exact main-branch jobs `static-quality` and `CodeQL analysis` completed successfully; every reported job step succeeded.
- The current main run built and uploaded all **7 skill ZIP packages**. Artifact: `karyapilot-free-open-skill-packages`, ID `17308673239`, digest `sha256:c6cbabb3f04f2d40cc8a013c78b447b4e2b5cc8644b35d00410e4ffa478f36b9`, expires **18 January 2027**.
- Detailed suite counts were independently inspected on the fully tested PromptFoundry PR head `49db32308887bf6b629ee1d99fed124e16e417cc`, merged into main unchanged as product code:
  - Repository validator: **7 skills, 13 agents, 0 errors, 0 warnings**.
  - Factory regression: **16 passed**; agent configuration: **4 passed**.
  - Prompt/blueprint integrity: **9 passed**; Claude export: **6 passed**.
  - InvoiceBridge AP deterministic helpers: **26 passed**; SupplyChain Signal deterministic helpers: **27 passed**.
  - All **7 skill ZIPs** and SHA-256 sidecars were generated.
- The main-branch push above reran Quality CI and CodeQL successfully after the documentation-only merge.

A successful CodeQL workflow is not a security certification and does not prove zero open alerts. Review GitHub Security alerts separately. ProofLoop, EvidenceBrief, Agent Interop and PromptFoundry behavior evaluation; InvoiceBridge/SupplyChain AI-agent behavior; and live LLM/client compatibility remain untested. Static export validation is not a live Claude Code test.

See [agent validation matrix](docs/AGENT_VALIDATION_MATRIX.md), [release readiness](docs/RELEASE_READINESS_2026-12-19.md) and [repository map](docs/REPOSITORY_MAP.md).

## Prompt and skill catalogues

- **112 original prompt templates** across 28 professional domains: [browse the prompt library](prompt-library/README.md).
- **112 skill blueprints** across 28 domains: [browse the blueprint registry](catalog/README.md). Blueprints are proposals, not shipped skills.
- Catalogue status, originality limits and the long-term 100,000-entry capacity roadmap: [catalogue strategy](docs/PROMPT_AND_SKILL_CATALOG_STRATEGY.md).
- PromptFoundry provides reusable prompt design and evaluation instructions. It does not guarantee model quality or runtime compatibility.

## Global domain coverage

The product factory is open to opportunities from all fields, not just business automation or software:

- **AI and digital technology:** AI/ML, agents, data science, software engineering, APIs, cloud, DevOps, SRE, databases, networking, cybersecurity (defensive), QA, accessibility, embedded systems, IoT, robotics and developer tools.
- **Industry and infrastructure:** manufacturing, construction, energy, utilities, transport, logistics, agriculture, mining, telecom and supply chains.
- **Professional and public services:** finance, accounting, insurance, legal operations, procurement, public services, governance and nonprofit work.
- **Human and knowledge sectors:** healthcare administration, education, research, HR, media, design, retail, hospitality and personal productivity.

See [Global Domain Taxonomy](docs/GLOBAL_DOMAIN_TAXONOMY.md) and [Portfolio Roadmap](docs/PORTFOLIO_ROADMAP_2026-12-19.md). These are research areas—not claims that every sector's skill has already been built or validated.

## Agent configuration test status

All 13 workspace agent definitions now have explicit relevant skill links. CI checks their YAML identity, description, tool/model policy, and the existence of each linked skill folder. This is a **static configuration test**, not a live LLM runtime test. See [Agent Validation Matrix](docs/AGENT_VALIDATION_MATRIX.md) for the exact meaning of PASS and the unrun behavior tests.

## AI runtime and technology compatibility

The portable skill package is the source of truth. Host-specific files are optional adapters and must not change the core workflow silently.

| Runtime / ecosystem | Current evidence |
|---|---|
| Agent Skills open format | Used as the portable package structure |
| Google Antigravity | Workspace specialist-agent definitions included; TenderLens has historical synthetic live-test evidence; new skills not live-tested here |
| Claude Code | Static export for 7 skills and 13 subagents is in CI; live runtime NOT TESTED |
| Cursor | Not live-tested for this portfolio |
| OpenAI Codex | Not live-tested for this portfolio |
| ChatGPT | Not live-tested for this portfolio |
| MCP-compatible hosts | A skill directory is not itself an MCP server; a separate MCP server/adapter is required for tool integrations |

Read [AI Runtime Compatibility](docs/AI_RUNTIME_COMPATIBILITY.md). Do not interpret a common file format as proof that every platform, model, tool, or feature behaves identically.

## Repository engineering

- .agents/skills/ — portable Agent Skills and supporting files (including PromptFoundry).
- .agents/agents/ — optional Antigravity workspace specialists.
- scripts/validate_repository.py — repository, skill, agent, link and secret-hygiene checks.
- scripts/package_skill.py — safe reproducible ZIP packaging and SHA-256 generation.
- scripts/test_quality_tools.py — validator and packager regression tests.
- scripts/test_agent_catalog.py — static checks for all 13 workspace agent definitions.
- scripts/test_knowledge_catalog.py — prompt/blueprint integrity, uniqueness and near-duplicate checks.
- scripts/export_claude_code.py — creates Claude Code skills and 13 subagent files from canonical sources; static export is not a live runtime test.
- .github/workflows/skill-quality.yml — pull-request tests and free installable ZIP artifacts.
- .github/workflows/codeql.yml — scheduled and pull-request static analysis.
- .github/dependabot.yml — dependency update proposals.
- CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md — community and safety processes.

## Install and run locally

Requirements depend on the skill. The deterministic helpers currently use Python 3.10+; development validation uses Python 3.12 in CI.

    python3 -m pip install -r requirements-dev.txt
    python3 scripts/validate_repository.py
    python3 scripts/test_quality_tools.py
    python3 -m unittest discover -s .agents/skills/invoicebridge-ap/tests -p "test_*.py"
    python3 -m unittest discover -s .agents/skills/supplychain-signal/tests -p "test_*.py"

Package any skill:

    python3 scripts/package_skill.py .agents/skills/agent-interop --out dist

Every package is free to download, reuse, fork, modify and redistribute under the MIT License, subject to preserving the license notice and any third-party notices.

## Contributing

We welcome feature proposals, domain packs, new skills, translations, reproducible bug reports, security reviews, and runtime adapters. Start with [CONTRIBUTING.md](CONTRIBUTING.md), [the global roadmap](docs/PORTFOLIO_ROADMAP_2026-12-19.md), and the [product opportunity issue form](https://github.com/iamTechieAman/karyapilot-skills/issues/new?template=product_opportunity.yml).

## Sponsorship

Sponsorship is optional and supports maintenance of free public work. It does not buy ownership, commercial exclusivity, roadmap control, special support, priority review, or additional product features.

[GitHub Sponsors: iamTechieAman](https://github.com/sponsors/iamTechieAman) · [Sponsorship and funding policy](docs/OPEN_SOURCE_AND_SPONSORSHIP.md)

The repository's .github/FUNDING.yml is prepared for GitHub's Sponsor button. GitHub displays it from the default branch when the repository's Sponsorship feature is enabled; the maintainer must also complete and receive approval for their GitHub Sponsors profile. See the official [repository Sponsor button guide](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository) and [personal sponsor setup guide](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-your-personal-account).

## Trust and limitations

Automated tests and successful static analysis are necessary checks, not guarantees of correctness, legal compliance, security certification, customer demand, or cross-runtime compatibility. Each skill documents what was tested, what was not tested, and where qualified human review is required. Do not put real customer, personal, confidential, or credential data in public issues, fixtures, examples, or commits.

## License

[MIT License](LICENSE). All skills and factory tooling in this repository are free and open source unless a specific third-party notice states otherwise.
