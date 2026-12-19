# GitHub Integration Status

**Repository:** `iamTechieAman/karyapilot-skills`  
**Review date:** 19 December 2026  
**Verified commit:** `7908f84cc4872bb4fdb3e65366c840a219577ac2`

## Confirmed repository integration

- Repository is public and available to the connected GitHub App.
- Feature branch: `feat/karyapilot-foundry-expansion`.
- Open draft PR #1: https://github.com/iamTechieAman/karyapilot-skills/pull/1
- 11 commits ahead of `main`; the default branch has not been changed.
- Root and each of the six standalone skill packages have MIT LICENSE files.
- Six portable skills form the proposed global portfolio: ProofLoop, EvidenceBrief, InvoiceBridge AP, SupplyChain Signal, TenderLens India (regional pack), and Agent Interop.

## Latest checks

- Quality CI: SUCCESS — run [50482274906](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482274906).
- CodeQL Security Analysis: SUCCESS — run [50482274918](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482274918).
- Factory regression tests: 16 passed.
- InvoiceBridge AP helper tests: 26 passed.
- SupplyChain Signal helper tests: 27 passed.
- All six installable ZIPs and SHA-256 manifests were built and uploaded.
- Combined artifact: `karyapilot-free-open-skill-packages`, artifact ID `17308055033`, expires 18 January 2027.

## Sponsorship state

**Configuration prepared; sponsor button not yet confirmed live.**

The `FUNDING.yml` file is present on the feature branch. It must reach the default branch before GitHub can use it for the repository Sponsor button. The repository's Sponsorship feature must also be enabled and the maintainer's GitHub Sponsors profile must complete account-level review/onboarding. A funding file does not complete the personal application, payout/tax onboarding or approval process.

The official project remains free. Sponsorship is optional and never unlocks skills, updates, priority review or support guarantees. Costs from third-party AI providers, APIs, cloud hosts and software are outside this repository's control.

## Branch protection state

Native `main` protection remains **NOT CONFIRMED**:
- Rulesets listing returned an empty list at the last check.
- Classic branch-protection read returned HTTP 403 because the connected GitHub App lacks the Administration permission needed for that endpoint.
- Selecting "all repositories" does not grant Administration permission.

See [GITHUB_BRANCH_PROTECTION_AND_SECURITY.md](GITHUB_BRANCH_PROTECTION_AND_SECURITY.md) for the permission request and exact target rules.

## Pending owner actions

1. Complete GitHub Sponsors profile review and enable the repository Sponsorship feature.
2. Enable/re-authorize GitHub App Administration read/write if native branch protection is to be automated through the connector.
3. Review and merge the draft PR when the owner is satisfied with remaining behavior/runtime and independent-review gates.
4. Publish packages only to directories that permit free MIT-licensed distribution; no marketplace submission is recorded.
