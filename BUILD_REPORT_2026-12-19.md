# KaryaPilot Foundry — Build and Verification Report

**Report date:** 19 December 2026  
**Repository:** iamTechieAman/karyapilot-skills  
**Review branch:** feat/karyapilot-foundry-expansion  
**Latest fully CI-verified snapshot:** a7a422c57f0d7b471d06e1965292e55a55d154d5
**Implementation test baseline:** 7908f84cc4872bb4fdb3e65366c840a219577ac2  
**Status:** Global/open-source project and PromptFoundry follow-up merged to main; runtime behavior tests and governance controls remain outstanding.

## Scope of this revision

- Replace the proprietary commercial license with MIT across the root repository and all initially delivered skill packages.
- Make every skill free to use, fork, modify, redistribute and contribute to; no paid tier, per-install fee or sponsor gate.
- Configure optional GitHub Sponsors support. Account-level approval and default-branch settings remain separate.
- Expand KaryaPilot's scope globally across industries, professions, programming languages, technology stacks, AI runtimes and model providers.
- Keep TenderLens India as a dated India-specific regional pack, not as the global product scope.
- Add Agent Interop for runtime capability and portability evidence.
- Harden InvoiceBridge and SupplyChain identity reconciliation.
- Update package validator, safe packager, skill CI workflow and free community release documents.

## Latest completed CI verification — tested snapshot

- Quality CI: SUCCESS — [run #13](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482779209).
- CodeQL workflow: SUCCESS — [run #11](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482779228).
- Exact PR head: `a7a422c57f0d7b471d06e1965292e55a55d154d5`.
- Validator: 6 skills, 13 agents, 0 errors, 0 warnings.
- Factory regression: 16 passed; InvoiceBridge AP: 26 passed; SupplyChain Signal: 27 passed.
- Artifact: `karyapilot-free-open-skill-packages`, ID `17308100698`, expires 18 January 2027.

Follow-up documentation/governance commits were pushed after this tested snapshot and have fresh checks running; consult the live PR checks for their result. A successful CodeQL workflow is not a security certification or proof of zero open alerts. The latest Security alert inventory remains for maintainer review.

## Latest CI verification

| Check | Result | Evidence |
|---|---|---|
| Repository validation | PASS | Quality CI run #11 |
| Factory regression tests | PASS — 16 tests | Quality CI run #11 |
| InvoiceBridge AP helper | PASS — 26 tests | Quality CI run #11 |
| SupplyChain Signal helper | PASS — 27 tests | Quality CI run #11 |
| Package creation | PASS — 6 initial standalone ZIPs | Quality CI run #11 |
| Standalone license inclusion | PASS — 6/6 initial ZIPs include MIT LICENSE | Artifact inspected |
| ZIP checksum creation | PASS — SHA-256 sidecars generated | Quality CI run #11 |
| CodeQL Security Analysis workflow | SUCCESS | CodeQL run #9 |

Quality run: https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482274906  
CodeQL run: https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482274918  
Combined artifact ID: 17308055033, `karyapilot-free-open-skill-packages`, expires 18 January 2027.

A successful CodeQL workflow is not a security certification or a proof that all possible findings are absent.

## Follow-up additions — PromptFoundry and Claude Code export

- PromptFoundry is a seventh skill package in the follow-up branch; its behavior scenarios are documented but NOT RUN.
- Claude Code exporter creates local `.claude/skills/` and `.claude/agents/` from canonical source files; export/static checks do not launch Claude Code.
- Follow-up CI now includes the workspace agent configuration suite, prompt/blueprint catalogue integrity and near-duplicate hygiene tests, Claude exporter tests and PromptFoundry ZIP packaging.
- Follow-up validation must be judged from the current follow-up PR head, not from the earlier six-package artifact.

## Follow-up CI verification — current head

Verified PR head: `49db32308887bf6b629ee1d99fed124e16e417cc`

- Quality CI: PASS — [run #31](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486159906).
- CodeQL workflow: PASS — [run #29](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486159908).
- Repository validator: 7 skills, 13 agents, 0 errors, 0 warnings.
- Factory: 16 passed; agent configuration suite: 4 passed; prompt/blueprint integrity suite: 9 passed; Claude export suite: 6 passed.
- InvoiceBridge helper: 26 passed; SupplyChain helper: 27 passed.
- Seven ZIPs and SHA-256 sidecars built; artifact ID `17309102634`, expires 18 January 2027.
- Claude exporter confirmed a static export plan for 7 skills and 13 subagents; no Claude runtime was launched.

## Final merged delivery status

- Current main commit: `f7adbf95ff0a51f2b53b07b740c62a1d479047ee`.
- PR #1 and PR #3 are MERGED.
- Follow-up Quality CI: [run #31](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486159906) — SUCCESS.
- Follow-up CodeQL: [run #29](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486159908) — SUCCESS.
- Main push Quality CI: [run #34](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486546424) — SUCCESS.
- Main push CodeQL: [run #32](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486546441) — SUCCESS.
- The main-run artifact ID is `17308673239`, digest `sha256:c6cbabb3f04f2d40cc8a013c78b447b4e2b5cc8644b35d00410e4ffa478f36b9`, expires 18 January 2027.
- Validator: 7 skills / 13 agents / 0 errors / 0 warnings.
- Factory 16; agent config 4; prompt/blueprint 9; Claude exporter 6; InvoiceBridge 26; SupplyChain 27 tests passed.
- Seven-package artifact ID `17309102634`, expires 18 January 2027.

## Outstanding evidence

- ProofLoop 21 behavioral scenarios: NOT RUN.
- EvidenceBrief 18 behavioral scenarios: NOT RUN.
- Agent Interop 15 behavioral scenarios: NOT RUN.
- InvoiceBridge AI skill behavior: NOT RUN; only its deterministic helper tests passed.
- SupplyChain Signal AI skill behavior: NOT RUN; only its deterministic helper tests passed.
- Live runtime compatibility for each named client/version: NOT RUN except the historical TenderLens Antigravity review dated 2 December 2026.
- Customer interviews, observed pilots, professional sign-off and marketplace publication: NOT performed.
- Native main-branch protection: NOT CONFIRMED due the connected GitHub App Administration permission limitation documented in the branch-protection runbook.

## Sponsorship

`.github/FUNDING.yml` is configured for GitHub Sponsors. The Sponsor button will only appear after the PR is merged to the default branch, the repository Sponsorship feature is enabled, and the maintainer's GitHub Sponsors profile is approved/onboarded. No account-level enrollment is claimed.
