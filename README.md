# KaryaPilot Labs — Evidence-First AI Agent Skills

**Problem-led AI workflows. Traceable evidence. Independent quality gates.**

KaryaPilot Labs builds portable Agent Skills for repeatable real-world work across procurement, AI reliability, research, finance operations and supply chain operations. Each product aims to solve a bounded workflow, not act as a generic prompt wrapper.

> Repository visibility: Public. Product licensing: Proprietary; see LICENSE. Public source visibility does not grant permission to redistribute commercial skill packages.

## Portfolio

| Product | Category | Version | Status | Path |
|---|---|---:|---|---|
| TenderLens India | Procurement | 1.0.0 | Existing package; historical synthetic QA recorded; marketplace publication must be independently confirmed | .agents/skills/tenderlens-india/ |
| ProofLoop | AI agent reliability | 0.1.0 | Development; static package checks pass; 21 behavioral scenarios NOT RUN | .agents/skills/proofloop-agent-auditor/ |
| EvidenceBrief | Research verification | 0.1.0 | Development; static package checks pass; 18 behavioral scenarios NOT RUN | .agents/skills/evidencebrief/ |
| InvoiceBridge AP | Finance operations | 0.1.1 | Development; 19 deterministic helper tests PASS; skill-level behavior NOT RUN | .agents/skills/invoicebridge-ap/ |
| SupplyChain Signal | Procurement and logistics operations | 0.1.0 | Development; 20 deterministic helper tests PASS; skill-level behavior NOT RUN | .agents/skills/supplychain-signal/ |

## Quality engineering

- .agents/agents/ — optional Antigravity workspace agent definitions; portable skills remain separate in .agents/skills/.
- scripts/validate_repository.py — Agent Skill, Antigravity-agent, relative-link and repository secret-file/text scan.
- scripts/test_quality_tools.py — regression tests for validator and safe deterministic packaging.
- scripts/package_skill.py — reproducible ZIP packaging, path traversal/symlink rejection and SHA-256.
- .github/workflows/skill-quality.yml — PR CI, tests, package checks and downloadable artifacts.
- .github/workflows/codeql.yml — scheduled and PR CodeQL static analysis.
- .github/dependabot.yml — weekly GitHub Actions and Python dependency update checks.
- docs/FACTORY_QUALITY_GATES.md — product lifecycle and release blockers.
- docs/GITHUB_BRANCH_PROTECTION_AND_SECURITY.md — desired main-branch controls and current permission limitation.

## Verified CI snapshot

On 19 December 2026, the KaryaPilot Skill Quality workflow passed for implementation commit `7ffa0fe7ff55e13059757c1ae05b83cdf8a67dcb`:
- 5 skill packages and 13 workspace agents: 0 errors, 0 warnings.
- Factory QA: 12 tests passed.
- InvoiceBridge AP helper: 19 tests passed.
- SupplyChain Signal helper: 20 tests passed.
- Four new skill ZIPs passed package integrity checks; SHA-256 manifests were uploaded.

[View successful quality workflow](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50478738864) · [View successful CodeQL workflow](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50478738816)

These checks do not prove model behavior, customer demand, formal security certification or live runtime compatibility.

## Downloadable skill packages

The four new ZIP packages and their SHA-256 files are available in the `karyapilot-skill-packages` workflow artifact for 30 days from the run:
[Download from GitHub Actions](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50478738864)

Package an individual skill locally:

    python3 scripts/package_skill.py .agents/skills/supplychain-signal --out dist

## Local validation

    python3 -m pip install -r requirements-dev.txt
    python3 scripts/validate_repository.py
    python3 scripts/test_quality_tools.py
    python3 -m unittest discover -s .agents/skills/invoicebridge-ap/tests -p "test_*.py"
    python3 -m unittest discover -s .agents/skills/supplychain-signal/tests -p "test_*.py"

## Important limitations

Static validation and deterministic helper tests do not prove model behavior, security certification, factual accuracy, runtime compatibility or customer demand. Behavioral tests must run separately in each advertised agent host. Critical/high unresolved risks block release. No product is described as certified or guaranteed safe.

## Contributing and licensing

Read CONTRIBUTING.md, SECURITY.md and docs/FACTORY_QUALITY_GATES.md. Use synthetic fixtures only. Do not commit credentials, customer data or personal information. The proprietary LICENSE remains in force.
