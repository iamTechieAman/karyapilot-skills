# GitHub Integration and Governance Status

**Repository:** `iamTechieAman/karyapilot-skills`  
**Default branch:** `main`  
**Current main commit:** `f7adbf95ff0a51f2b53b07b740c62a1d479047ee`  
**Review date:** 19 December 2026

## Main-branch delivery status

The global/open-source expansion is merged to `main`.

- [PR #1 — global open-source expansion](https://github.com/iamTechieAman/karyapilot-skills/pull/1): MERGED.
- [PR #3 — PromptFoundry and Claude Code export](https://github.com/iamTechieAman/karyapilot-skills/pull/3): MERGED.
- [PR #4 — post-merge governance synchronization](https://github.com/iamTechieAman/karyapilot-skills/pull/4): MERGED.
- Current main commit: `f7adbf95ff0a51f2b53b07b740c62a1d479047ee`.

## Current catalogue inventory

| Asset type | Count | Meaning |
|---|---:|---|
| Portable Agent Skill packages | 7 | Six original packages plus PromptFoundry |
| Workspace specialist agents | 13 | Antigravity/workspace agent definitions; statically validated, not all live-run |
| Prompt templates | 112 | 28 domains × 4 starter prompt patterns |
| Skill blueprints | 112 | 28 domains × 4 proposals; not installable skills |
| Claude Code export | 7 skills + 13 subagents | Static local export bridge; not live runtime proof |

The project does **not** claim 100,000 items. The long-term catalogue strategy requires distinct workflows, provenance, tests and maintenance before adding more entries.

## Latest successful follow-up validation

Verified on PR #3 head `49db32308887bf6b629ee1d99fed124e16e417cc`, merged unchanged into main:

- Quality CI: **SUCCESS** — [run #31](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486159906).
- CodeQL workflow: **SUCCESS** — [run #29](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486159908).
- Repository validator: 7 skills, 13 agents, 0 errors, 0 warnings.
- Factory regression: 16 passed.
- Agent configuration suite: 4 passed.
- Prompt/blueprint catalogue integrity suite: 9 passed.
- Claude export suite: 6 passed; static export check found 7 skills and 13 subagents.
- InvoiceBridge AP helper: 26 passed; SupplyChain Signal helper: 27 passed.
- All 7 packages and SHA-256 sidecars built.

Artifact: `karyapilot-free-open-skill-packages`, ID `17309102634`, digest `sha256:ec06cb757110eb6e1d67f96692ef82e5d47676c7456ea47410e30d40c3aa99ef`, expires **18 January 2027**.

Current `main` commit `f7adbf95ff0a51f2b53b07b740c62a1d479047ee` has fresh push checks: Quality CI **SUCCESS** [run #34](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486546424) and CodeQL **SUCCESS** [run #32](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486546441). The `static-quality` and `CodeQL analysis` jobs completed with every reported step successful. The main-run seven-package artifact is ID `17308673239`, digest `sha256:c6cbabb3f04f2d40cc8a013c78b447b4e2b5cc8644b35d00410e4ffa478f36b9`, expires **18 January 2027**.

## Runtime behavior and product-readiness boundaries

- ProofLoop: 21 behavioral scenarios NOT RUN.
- EvidenceBrief: 18 behavioral scenarios NOT RUN.
- Agent Interop: 15 behavioral scenarios NOT RUN.
- PromptFoundry: 15 behavioral scenarios NOT RUN.
- InvoiceBridge and SupplyChain AI-agent behavior NOT RUN; their deterministic helper suites passed.
- The 13 agents' YAML, tool contracts and skill references are statically validated. This is not evidence that each agent was launched or completed a task.
- Claude exporter creates local `.claude/skills/` and `.claude/agents/` files. Static export tests passed; Claude Code itself was not launched.
- New portfolio live compatibility is not established for Claude Code, claude.ai, Claude API, Antigravity, Cursor, Codex, ChatGPT, Gemini or all other hosts.
- Customer interviews, observed pilots, domain-professional sign-off and marketplace publication are not claimed.

## Main branch protection — NOT CONFIRMED

The classic branch-protection API read for `main` returned HTTP 403 because the connected GitHub App does not expose the Administration permission needed to inspect this endpoint. The available integration has no native branch-ruleset write action.

Do not claim `main` is protected until an active ruleset is verified in GitHub Settings or through an authorized API. Configure protection before future production merges:
- Require a pull request.
- Require `static-quality` and `CodeQL analysis`.
- Require conversations to be resolved.
- Block force pushes and branch deletion.
- Include administrators / prevent bypass.
- Require an independent approval only when a second reviewer is available.

Exact steps: [Branch Protection and Security Runbook](GITHUB_BRANCH_PROTECTION_AND_SECURITY.md).

## Sponsorship — configured, activation pending

- `.github/FUNDING.yml` is now present on `main`.
- Repository Sponsorship feature must be enabled in GitHub settings.
- The maintainer's GitHub Sponsors profile must complete approval and payout/tax onboarding.
- Sponsorship remains optional and never gates product access or contributions.

## Repository About panel

The repository description, website and topics are GitHub metadata separate from README content. They still require editing in the repository About gear; see the handoff details in the final maintainer notes. The README itself is already globally positioned.

## Maintainer follow-through

1. Enable and verify native branch rules.
2. Review the current GitHub Security alert inventory separately; a passing CodeQL workflow is not proof of zero alerts.
3. Complete GitHub Sponsors onboarding and repository Sponsor-button activation if desired.
4. Execute outstanding behavioral and named-runtime tests before production releases.
5. Obtain independent security, domain, data-governance and accessibility reviews where relevant.
