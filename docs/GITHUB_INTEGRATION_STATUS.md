# GitHub Integration and Governance Status

**Repository:** `iamTechieAman/karyapilot-skills`  
**Review date:** 19 December 2026  
**Default branch:** `main`  
**Working branch:** `feat/karyapilot-foundry-expansion`  
**Last fully CI-verified snapshot:** `a7a422c57f0d7b471d06e1965292e55a55d154d5`

## Repository identity and access

- Visibility: Public.
- Default branch: `main`.
- The connected GitHub account reports admin, maintain, push and pull permissions.
- Current change set is in draft PR #1; `main` has not been changed.
- PR file/commit counts change as the branch is updated; use the live PR for authoritative counts.
- PR: https://github.com/iamTechieAman/karyapilot-skills/pull/1

## Latest completed CI evidence — tested snapshot

- Quality CI: **SUCCESS** — run [50482779209](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482779209).
- CodeQL Security Analysis workflow: **SUCCESS** — run [50482779228](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482779228).
- Repository validator: 6 skills, 13 agents, 0 errors, 0 warnings.
- Factory regression tests: 16 passed.
- InvoiceBridge AP helper tests: 26 passed.
- SupplyChain Signal helper tests: 27 passed.
- All six ZIP packages and SHA-256 files built and uploaded.
- Combined artifact: `karyapilot-free-open-skill-packages`, artifact ID `17308100698`, expires 18 January 2027.

Documentation/governance cleanup commits were added after this tested snapshot and triggered fresh CI/CodeQL runs; check the live PR checks for their completion. A passing CodeQL workflow is not a security certification or a zero-alert guarantee. A historical clear-text logging review thread on `scripts/validate_repository.py` is marked resolved and outdated. The current code-scanning alert inventory has not been verified through this connection and must be reviewed by the maintainer in GitHub Security.

## Main branch protection — NOT CONFIRMED

The classic branch-protection API read for `main` returned HTTP 403: the connected GitHub App does not have the Administration permission required to inspect that endpoint. A previous ruleset listing was empty, but that does not establish classic branch-protection state. The connector also has no native branch-protection write action.

**Do not report `main` as protected until the settings page or an authorized API confirms an active rule.**

Recommended rule configuration and manual setup are documented in [GITHUB_BRANCH_PROTECTION_AND_SECURITY.md](GITHUB_BRANCH_PROTECTION_AND_SECURITY.md).

## Sponsorship — configured, not live-confirmed

- `.github/FUNDING.yml` contains `github: [iamTechieAman]` on the feature branch.
- The file must be merged into `main`.
- Repository Sponsorship must be enabled in GitHub settings.
- The maintainer must complete and receive approval for the GitHub Sponsors profile and payout/tax onboarding.
- Optional sponsorship never gates access, skills, contribution, support priority or roadmap influence.

No account-level approval or live Sponsor button is claimed.

## Open-source and contribution controls

- Root repository and six standalone skill folders include MIT LICENSE files.
- CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, CODEOWNERS, pull request template, issue forms, Dependabot and CI workflows are present in the proposed branch.
- Issue forms use existing repository labels only; verify label names before adding new form defaults.
- CODEOWNERS records the owner as a reviewer, but does not replace native branch protection or independent review.

## Remaining owner actions

1. Enable a native ruleset for `main` using the runbook.
2. Review current Security alerts; resolve any active finding with code evidence, not only a passing workflow.
3. Complete GitHub Sponsors account approval/onboarding and enable repository Sponsorship if desired.
4. Run outstanding behavioral and runtime tests listed in the release-readiness report.
5. Obtain independent review where available, then mark the PR ready and merge when satisfied.

