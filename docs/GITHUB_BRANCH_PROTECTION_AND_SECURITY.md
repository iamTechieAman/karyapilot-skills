# GitHub Branch Protection and Repository Security Runbook

**Repository:** iamTechieAman/karyapilot-skills  
**Reviewed:** 19 December 2026

## Current observed state

- Repository visibility: Public.
- Default branch: main.
- Repository metadata reports admin/maintain/push permissions for the connected account.
- GitHub App installation selection is set to all repositories.
- A previous repository rulesets listing returned an empty array; this alone does not establish whether classic branch protection is active.
- The classic branch-protection endpoint for main returned HTTP 403 because the current connected GitHub App does not expose the Administration permission required to read that endpoint.
- No native branch-protection write operation is available through the connected GitHub tool set.

**Conclusion:** Main-branch protection is NOT CONFIRMED. An empty rulesets list does not prove that classic branch protection is absent. Do not claim main is protected until GitHub settings show an active rule and an API read confirms it.

## Latest verification note — 19 December 2026

The connected GitHub App returned HTTP 403 (`Resource not accessible by integration`) when reading `branches/main/protection`. Repository metadata reports admin access, but the managed GitHub App connection does not expose the Administration permission required by this endpoint. The available GitHub connector actions do not include a native branch-protection/ruleset write action. Therefore this runbook is the exact manual configuration plan; no rule is claimed to have been applied.

## Permission required

Selecting all repositories in the GitHub App installation is not the same as granting repository Administration access.

To automate native branch protection, reconnect/configure the GitHub App installation with repository permission:
- Administration: Read and write.

This scope is required for branch-protection/ruleset administration. Keep all other permissions least-privilege. After permission changes, re-check the repository and protection endpoints.

## Recommended main-branch ruleset

Target only refs/heads/main. Recommended settings:

1. Require pull requests before merging.
2. Require status checks:
   - static-quality
   - CodeQL analysis
3. Require conversations to be resolved.
4. Block force pushes.
5. Block branch deletion.
6. Include administrators / do not allow bypass.
7. Require linear history if the team's chosen merge method supports it.
8. Require signed commits only if the owner has a reliable signing workflow.
9. Require one approving review only when a second independent reviewer exists. A sole PR author cannot approve their own PR; do not create a deadlocked rule.
10. Do not require deployment checks until a real deployment environment exists.

Do not enable auto-merge until required status checks and review policy are configured and verified.

## Defense in depth already added in this branch

- PR-based feature-branch workflow.
- GitHub Actions static-quality CI.
- CodeQL v4 workflow.
- Dependabot weekly dependency update checks.
- CODEOWNERS and a PR checklist.
- Root-level static scan for common token formats and sensitive key/credential files.
- No force push to main; implementation changes remain in a feature branch.

These controls do not substitute for a native GitHub branch-protection rule.

## Verification after enabling

1. Open GitHub repository Settings → Rules → Rulesets (or Settings → Branches for classic protection).
2. Confirm a ruleset targets main and displays the required checks.
3. Attempt a test PR with a deliberately failing check and confirm merge is blocked.
4. Confirm branch deletion and force push are blocked.
5. Read the protection/ruleset API endpoint and archive the result in the audit log.

Official documentation:
- https://docs.github.com/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- https://docs.github.com/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
