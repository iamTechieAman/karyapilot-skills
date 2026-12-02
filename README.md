# KaryaPilot Labs — AI Agent Skills

**KaryaPilot Labs** builds professional, evidence-grounded, cross-agent AI Skills for business automation, developer productivity, research intelligence, personal productivity, and AI agent engineering.

Every skill is engineered to the [Agent Skills open specification](https://agentskills.io) (`SKILL.md` standard) and packaged for distribution on **MCP Market** (`https://mcpmarket.com`) and compatible AI agent runtimes (Google Antigravity, Claude Code, Cursor, OpenAI Codex, and ChatGPT).

---

## Brand Principles

1. **Real Utility Over Generic Prompts** — Structured workflows, deterministic evaluation rules, and reusable templates.
2. **Evidence-Grounded Outputs** — Every finding links to a source document, page/section, and explicit verification status.
3. **Cross-Agent Portability** — Works with standard file/document tools and degrades gracefully when optional integrations are unavailable.
4. **Security & Privacy by Design** — Zero hardcoded credentials, zero hidden network calls, and strict handling of confidential business documents.
5. **QA-Verified Releases** — Automated validation, synthetic test fixtures, and honest test reporting before release.

---

## Portfolio

| Product | Category | Version | Status | Path |
| :--- | :--- | :--- | :--- | :--- |
| **TenderLens India** | Business Automation | `1.0.0` | `READY TO PUBLISH` | [`.agents/skills/tenderlens-india`](.agents/skills/tenderlens-india/SKILL.md) |

See [docs/portfolio-roadmap.md](docs/portfolio-roadmap.md) for the multi-category product roadmap (Categories A–E).

---

## Repository Structure

```text
karyapilot-skills/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── .gitignore
├── docs/
│   ├── product-factory-playbook.md   # 10-stage Skill Product Factory SOP
│   └── portfolio-roadmap.md          # Category A-E product roadmap
├── scripts/
│   └── validate_skill.py             # Automated spec, link & security QA validator
├── .agents/
│   └── skills/
│       └── <skill-name>/             # Production skill packages (SKILL.md + references + assets + tests)
└── releases/
    └── <skill-name>/                 # Market research, listing copy, QA reports & release ZIPs
```

---

## Quick Validation

Run the automated skill validator across any skill directory:

```bash
python3 scripts/validate_skill.py .agents/skills/tenderlens-india
```

---

## Copyright & Licensing

© 2026 KaryaPilot Labs. **Private Repository — All Rights Reserved.** See [LICENSE](LICENSE) for proprietary commercial licensing terms governing KaryaPilot Labs' product factory and paid MCP Market skill distributions.
