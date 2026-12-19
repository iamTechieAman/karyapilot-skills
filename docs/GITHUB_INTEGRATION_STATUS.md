# GitHub Integration Status

**Repository:** \`iamTechieAman/karyapilot-skills\`  
**Review date:** 19 December 2026

## Confirmed repository integration

- Repository is public and available to the connected GitHub App.
- Feature branch: \`feat/karyapilot-foundry-expansion\`.
- Implementation is staged on a feature branch and proposed in draft PR #1.
- Root and individual skill packages are being migrated to the MIT License.
- Six portable skills are included in the proposed global portfolio: ProofLoop, EvidenceBrief, InvoiceBridge AP, SupplyChain Signal, TenderLens India (regional pack), and Agent Interop.
- CI and CodeQL workflows are configured; the new revision must pass fresh runs before verification claims are updated.
- \`.github/FUNDING.yml\` is prepared with the maintainer's GitHub Sponsors handle.

## Sponsorship state

**Configuration prepared; sponsor button not yet confirmed live.**

The FUNDING.yml file must reach the default branch before GitHub can use it for the repository Sponsor button. The repository's Sponsorship feature must also be enabled and the maintainer's GitHub Sponsors profile must complete account-level review/onboarding. A configuration file does not complete the personal application, bank/tax onboarding or approval process.

The official project remains free. Sponsorship is optional and never unlocks skills, updates, priority review or support guarantees. Costs from third-party AI providers, APIs, cloud hosts and software are outside this repository's control.

## Branch protection state

Native \`main\` protection remains **NOT CONFIRMED**:
- Rulesets listing returned an empty list at the last check.
- Classic branch-protection read returned HTTP 403 because the connected GitHub App lacks the Administration permission needed for that endpoint.
- Selecting "all repositories" does not grant Administration permission.

See [GITHUB_BRANCH_PROTECTION_AND_SECURITY.md](GITHUB_BRANCH_PROTECTION_AND_SECURITY.md) for the permission request and exact target rules.

## Pending owner actions

1. Complete GitHub Sponsors profile review and enable the repository Sponsorship feature.
2. Enable/re-authorize GitHub App Administration read/write if native branch protection is to be automated through the connector.
3. Review and approve the draft PR after current CI, runtime behavior and independent reviews are available.
4. Publish packages only to directories that permit free MIT-licensed distribution; no marketplace submission is recorded.
