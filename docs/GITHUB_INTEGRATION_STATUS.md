# GitHub Integration and Governance Status

**Repository:** `iamTechieAman/karyapilot-skills`  
**Review date:** 19 December 2026  
**Default branch:** `main`  
**Merged PR #1:** https://github.com/iamTechieAman/karyapilot-skills/pull/1  
**Follow-up branch:** `feat/promptfoundry-claude-code-export`

## Repository and main-branch status

- Repository is public; default branch is `main`.
- The global open-source expansion, 6 initial skill packages, 13 specialist-agent definitions, 112 prompt templates and 112 skill blueprints are now merged into `main`.
- PR #1 was merged at commit `9e396db9cfe0a433a0e88a92bc8efa14c3cbeabf`.
- PromptFoundry, the Claude Code export bridge, expanded CI checks and catalogue governance are being delivered in a separate follow-up PR to avoid replaying the already merged large change.
- Follow the live [repository](https://github.com/iamTechieAman/karyapilot-skills) and [pull requests](https://github.com/iamTechieAman/karyapilot-skills/pulls) for exact current refs.

## Quality and security evidence

The initial merged main release passed quality and CodeQL workflows on its PR head. The initial quality test evidence covered 6 skills, 13 workspace-agent configurations, 16 factory tests, 26 InvoiceBridge helper tests and 27 SupplyChain helper tests; the exact CI run and artifact are listed in the merged PR #1.

The follow-up PR adds:
- PromptFoundry as the seventh skill package.
- Static configuration tests for all workspace-agent definitions.
- Prompt and blueprint count, schema, ID and similarity-hygiene checks.
- A Claude Code static export bridge for canonical skills and 13 subagent definitions.
- CI packaging and per-skill SHA-256 artifacts for PromptFoundry.

Follow-up Quality CI and CodeQL passed on PR #3 head `3f5586b69ddf57029f88678c32de79aaae38692d`: Quality run #29 and CodeQL run #27. Quality verified 7 skills/13 agents with zero errors/warnings; factory 16, agent config 4, catalogue 9, Claude export 6, InvoiceBridge 26 and SupplyChain 27 tests passed. Seven ZIPs/checksums were uploaded as artifact `17308693937`, expiring 18 January 2027. PR #3 remains a draft pending review/merge. A successful CodeQL workflow is not a security certification or zero-alert guarantee. A successful CodeQL workflow is not a security certification or a zero-alert guarantee. The current code-scanning alert inventory still requires maintainer review.

## Runtime and behavior limits

- ProofLoop: 21 behavioral scenarios NOT RUN.
- EvidenceBrief: 18 behavioral scenarios NOT RUN.
- Agent Interop: 15 behavioral scenarios NOT RUN.
- PromptFoundry: 15 behavioral scenarios NOT RUN.
- InvoiceBridge/SupplyChain AI-agent behavior NOT RUN; only deterministic helper suites have pass evidence.
- The 13 Antigravity agent definitions can be statically configuration-tested; this is not proof each agent has run live.
- Claude Code export files are generated locally from canonical sources. Static export validation is not live Claude Code behavior testing.
- New portfolio live compatibility is not established for Claude Code, claude.ai, Claude API, Cursor, Codex, ChatGPT, Gemini or all other hosts.
- Customer interviews, observed pilots, professional sign-off and marketplace publication are not claimed.

## Main branch protection — NOT CONFIRMED

The classic branch-protection API read for `main` returned HTTP 403 because the connected GitHub App does not expose the Administration permission needed to inspect that endpoint. The available GitHub connector has no native branch-protection write operation.

Do not report `main` as protected until an active ruleset is confirmed in GitHub settings or through an authorized API. Use [the branch protection runbook](GITHUB_BRANCH_PROTECTION_AND_SECURITY.md) for the exact configuration.

## Sponsorship — configured, not live-confirmed

- `.github/FUNDING.yml` is on `main` after PR #1.
- Repository Sponsorship must still be enabled in GitHub settings.
- The maintainer's GitHub Sponsors profile must complete approval and payout/tax onboarding.
- Optional sponsorship never gates skill access, contributions, review priority or roadmap influence.

## Remaining maintainer controls

1. Configure and verify native rules for `main`.
2. Review current GitHub Security alerts and resolve active findings with evidence.
3. Complete GitHub Sponsors onboarding and repository Sponsorship activation if desired.
4. Run all remaining behavioral and named-runtime tests before production release.
5. Obtain independent review for security, domain, data governance and accessibility work where appropriate.
