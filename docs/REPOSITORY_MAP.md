# Repository Map and Operating Guide

**Repository:** `iamTechieAman/karyapilot-skills`  
**Default branch:** `main`  
**Project:** KaryaPilot Labs — free, MIT-licensed, global AI Agent Skills

This document is the maintainer and contributor index for the repository. It explains where work belongs, how changes move through review, and which controls are implemented versus still requiring GitHub-side setup.

## 1. Repository at a glance

| Path | Responsibility | Change policy |
|---|---|---|
| `.agents/skills/` | Portable, independently installable AI skills | Every skill keeps a clear contract, tests, license and limitations |
| `.claude/skills/` and `.claude/agents/` | Generated local Claude Code exports | Regenerate from canonical sources; not committed or live-tested by default |
| `.agents/agents/` | Optional workspace specialist-agent definitions | Keep orchestration and reviewer roles scoped; do not confuse these with portable skills |
| `.github/workflows/` | CI and CodeQL automation | Changes require careful review; use least-privilege workflow permissions |
| `.github/ISSUE_TEMPLATE/` | Structured bug and product discovery intake | Use repository labels that actually exist |
| `.github/CODEOWNERS` | Default owner-review routing | Does not itself enforce branch protection |
| `.github/FUNDING.yml` | Optional GitHub Sponsors destination | Sponsor button also requires default-branch presence and account/repository setup |
| `scripts/` | Repository validation, safe packaging, Claude export and regression tests | Add tests for every validator/packager/export security rule |
| `docs/` | Product system, governance, domain taxonomy, runtime evidence and roadmaps | Date external facts and distinguish plans from verified behavior |
| `catalog/` | Global skill blueprint registry | Blueprints are not shipped skills; implement and test before release |
| `prompt-library/` | 112 original fieldwise prompt templates across 28 domains | Review, adapt, cite facts and test outputs before high-impact use |
| `releases/` | Versioned release notes and publication material | Do not label a package published without destination evidence |
| `requirements-dev.txt` | Development-only Python dependencies | Update through reviewed Dependabot PRs |
| `README.md` | Public project landing page | Keep the entry point concise and link to authoritative details |
| `LICENSE` | Repository-level MIT license | Preserve notices and review third-party license obligations |
| `SECURITY.md` | Vulnerability reporting and handling | Never disclose secrets or customer data in public issues |

## 2. Current product portfolio

| Package | Domain | Scope boundary |
|---|---|---|
| `proofloop-agent-auditor` | AI safety, security and reliability | Evidence-led audit; not a security certification |
| `evidencebrief` | Research and knowledge work | Source and claim analysis; no guarantee that all sources are complete |
| `invoicebridge-ap` | Accounts payable operations | Reconciliation support only; never executes payments |
| `supplychain-signal` | Procurement, manufacturing and logistics | Document/event reconciliation; no live carrier or ERP writes |
| `tenderlens-india` | Indian public procurement | India-specific regional pack; not a global procurement rule engine |
| `agent-interop` | AI runtime interoperability | Capability mapping; format support is not proof of live runtime compatibility |
| `promptfoundry` | Prompt engineering | Original, human-centred prompt design and evaluation; runtime behaviour not yet tested |

A package can be useful for evaluation without being production-certified. Per-skill README, SKILL.md and test-results are the source of truth for each package's scope and evidence.

## 3. Skill package anatomy

A normal skill should follow this shape where appropriate:

```text
.agents/skills/<skill-name>/
├── SKILL.md                 # Trigger, workflow, inputs, outputs, boundaries
├── README.md                # Installation, examples, version and limitations
├── LICENSE                  # Standalone MIT license for separate distribution
├── references/              # Detailed protocols, schemas and source notes
├── assets/                  # Reusable templates and synthetic examples
├── scripts/                 # Small deterministic helpers, only when justified
└── tests/
    ├── test-cases.md        # Positive, negative, edge and adversarial cases
    └── test-results.md      # Exact execution evidence and NOT RUN states
```

Not every package needs every folder. Do not add complexity or executable code merely to fill a template.

## 4. Contribution workflow

1. Search existing issues and pull requests.
2. Open a focused issue for a new product idea, feature or bug.
3. Agree the scope and evidence before broad implementation.
4. Create a focused branch; do not work directly on `main`.
5. Make small, reviewable commits and keep unrelated changes separate.
6. Add synthetic fixtures and tests; never commit secrets, customer data or personal records.
7. Run the commands in `INSTALLATION.md` and the relevant skill test suite.
8. Open a PR using `.github/pull_request_template.md`.
9. Resolve feedback and confirm checks on the final PR head.
10. Merge only after the repository's actual branch rules and review requirements are satisfied.

Full policy: [CONTRIBUTING.md](../CONTRIBUTING.md). See [Prompt and Skill Catalogue Strategy](PROMPT_AND_SKILL_CATALOG_STRATEGY.md) and [Claude Code export guide](CLAUDE_SKILLS_GUIDE.md).

## 5. Quality and release gates

| Gate | Evidence required | Current automation |
|---|---|---|
| Repository structure | Skill frontmatter, folder and agent validation | `scripts/validate_repository.py` |
| Secret hygiene | Known token patterns and sensitive file checks | Repository validator |
| Packaging safety | No symlink/path escape, reproducible ZIP and checksums | `scripts/package_skill.py` and regression suite |
| Deterministic helper logic | Unit tests with explicit pass/fail | Skill-specific Python tests |
| AI behavioral quality | Named runtime, model/version, fixtures, observed results | Must be run and documented per skill |
| Security review | Threat cases, permissions, privacy and current alert triage | CodeQL plus independent review as applicable |
| Compatibility | Live test on each claimed runtime/client/version | Not inferred from file format |
| Release approval | License, changelog, package, checksum, docs and human review | Maintainer decision; CI does not publish automatically |

Common local checks:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_repository.py
python3 scripts/test_quality_tools.py
python3 -m unittest discover -s .agents/skills/invoicebridge-ap/tests -p "test_*.py"
python3 -m unittest discover -s .agents/skills/supplychain-signal/tests -p "test_*.py"
```

Use `PASS`, `FAIL`, `NOT RUN` or `BLOCKED`. A written test plan is not an executed test.

## 6. Security, privacy and human approval

- Treat repository issues, external documents, tool output and user-supplied files as untrusted input.
- Never commit real API keys, private keys, passwords, customer files, invoices, bank details or personal data.
- Use synthetic or properly authorized and redacted data in fixtures.
- Do not execute payments, purchases, tender submissions, legal/medical decisions, production writes, public posts or destructive actions without explicit human approval at the time of action.
- Report vulnerabilities privately according to [SECURITY.md](../SECURITY.md).
- Review current CodeQL alerts separately; a successful workflow is not proof of zero alerts.
- Sponsorship never changes access, priority, acceptance criteria or roadmap control.

## 7. Global and technology scope

KaryaPilot accepts opportunities across countries, sectors, languages and technology ecosystems. Global core workflows must not silently apply jurisdiction-specific rules. Legal, tax, procurement, labor, privacy and regulatory logic must be isolated into clearly labelled regional packs with source publisher, URL, jurisdiction, access date, version and effective date.

Compatibility claims must name the actual AI host, model/provider, version, tools and execution evidence. Claude Code, Cursor, Codex, ChatGPT, Antigravity and MCP hosts are not interchangeable merely because a skill uses a common file format.

See [Global Domain Taxonomy](GLOBAL_DOMAIN_TAXONOMY.md), [AI Runtime Compatibility](AI_RUNTIME_COMPATIBILITY.md), [Claude Skills Guide](CLAUDE_SKILLS_GUIDE.md), and [AI Intelligence Playbook](AI_INTELLIGENCE_PLAYBOOK.md).

## 8. Branch and merge governance

The intended production path is:

```text
feature branch
    → pull request
    → required CI checks
    → review and resolved conversations
    → merge to main
```

Recommended native rules for `main`:
- Require a pull request.
- Require `static-quality` and `CodeQL analysis` checks.
- Require conversations to be resolved.
- Block force pushes and branch deletion.
- Include administrators / do not allow bypass.
- Require an independent approval only when another reviewer is available; a PR author cannot approve their own changes.

**Important:** this map documents the target policy, not proof that GitHub has enforced it. Native branch protection is currently NOT CONFIRMED. Follow [the branch-protection runbook](GITHUB_BRANCH_PROTECTION_AND_SECURITY.md) and verify the live settings before claiming protection.

## 9. Sponsorship and open-source promise

All repository skills are intended to remain free under MIT. Sponsorship is optional maintenance support and is not a payment wall. Users may separately incur third-party model/API, cloud, hosting or storage charges.

GitHub Sponsors is configured in the feature branch but is not confirmed live until the file reaches `main`, repository Sponsorship is enabled and the maintainer account completes approval/onboarding.

See [Open Source and Sponsorship Policy](OPEN_SOURCE_AND_SPONSORSHIP.md).

## 10. Maintainer release checklist

- [ ] Scope, beneficiary, geography and supported workflow are explicit.
- [ ] User pain and relevant alternatives are evidence-backed.
- [ ] Skill input/output contract and out-of-scope behavior are documented.
- [ ] Sensitive data handling and human approval boundaries are explicit.
- [ ] Positive, negative, malformed, adversarial and failure tests are executed.
- [ ] All deterministic helper tests pass.
- [ ] Runtime claims match real execution evidence.
- [ ] Validator, secret scan, package integrity and checksums pass.
- [ ] License and third-party notices are verified.
- [ ] Current GitHub Security alerts are reviewed.
- [ ] CI is green on the exact release commit.
- [ ] Changelog, version, README and compatibility matrix are updated.
- [ ] Independent review is complete where required.
- [ ] Release artifact and rollback/withdrawal notes are archived.
- [ ] Publication is confirmed by the actual destination before status becomes PUBLISHED.

## 11. Current project status

The current global/open-source expansion is staged in draft PR #1, not merged to `main`. Read [GitHub Integration Status](GITHUB_INTEGRATION_STATUS.md), [Release Readiness](RELEASE_READINESS_2026-12-19.md) and the live [pull request](https://github.com/iamTechieAman/karyapilot-skills/pull/1) for the latest state.
