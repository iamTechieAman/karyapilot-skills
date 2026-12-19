# KaryaPilot Labs — Evidence-First AI Agent Skills

**Problem-led AI workflows. Traceable evidence. Independent quality gates.**

KaryaPilot Labs builds portable Agent Skills for real work across procurement, AI agent reliability, research intelligence and business operations. Each product aims to deliver a repeatable workflow—not a generic prompt wrapper.

> Repository visibility: Public. Product licensing: Proprietary; see `LICENSE`. Public source visibility does not grant permission to redistribute commercial skill packages.

## Portfolio

| Product | Category | Version | Status | Path |
|---|---|---:|---|---|
| TenderLens India | Business automation / procurement | 1.0.0 | Existing package; marketplace publication must be independently confirmed | `.agents/skills/tenderlens-india/` |
| ProofLoop | AI agent engineering / reliability audit | 0.1.0 | Development; behavioral tests not yet run | `.agents/skills/proofloop-agent-auditor/` |
| EvidenceBrief | Research intelligence / claim verification | 0.1.0 | Development; behavioral tests not yet run | `.agents/skills/evidencebrief/` |
| InvoiceBridge AP | Finance operations / AP controls | 0.1.0 | Development; 9 deterministic helper tests pass; skill behavior not yet run | `.agents/skills/invoicebridge-ap/` |

See `docs/PORTFOLIO_ROADMAP_2026-12-19.md` for future problem areas and `docs/MARKET_RESEARCH_UPDATE_2026-12-19.md` for dated research signals and open validation questions. `BUILD_REPORT_2026-12-19.md` records exactly what was verified and what remains untested.

## Quality system

- `.agents/agents/` — optional Antigravity workspace agent definitions; the Agent Skills in `.agents/skills/` remain separate portable packages.
- `scripts/validate_repository.py` — repository-wide static skill checks.
- `scripts/test_quality_tools.py` — unit tests for validator, Antigravity agent schema and reproducible packaging.
- `scripts/package_skill.py` — safe ZIP packaging with SHA-256 checksum.
- `.github/workflows/skill-quality.yml` — CI for static checks, tooling tests and package validation.
- `docs/FACTORY_QUALITY_GATES.md` — product lifecycle and release blockers.
- `docs/ANTIGRAVITY_AGENT_COMPATIBILITY.md` — current custom-agent discovery, tools and execution-policy notes.

## Local validation

```bash
python3 scripts/validate_repository.py
python3 scripts/test_quality_tools.py
python3 scripts/package_skill.py .agents/skills/proofloop-agent-auditor --out dist
python3 scripts/package_skill.py .agents/skills/evidencebrief --out dist
python3 scripts/package_skill.py .agents/skills/invoicebridge-ap --out dist
python3 -m unittest discover -s .agents/skills/invoicebridge-ap/tests -p "test_*.py"
```

No external integrations or production systems are invoked by these checks.

## Important limitations

Static validation does not prove model behavior, security, factual accuracy or live runtime compatibility. Behavioral tests must be executed separately in each supported agent host and reported honestly. Critical/high unresolved risks block release. No product is described as certified or guaranteed safe.

## Contributing

Read `CONTRIBUTING.md` and `docs/FACTORY_QUALITY_GATES.md`. Use synthetic fixtures only. Do not include credentials, personal data or customer documents. The repository's proprietary license remains in force; contributions and reuse are subject to its terms.
