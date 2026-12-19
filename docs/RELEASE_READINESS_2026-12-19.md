# KaryaPilot Release Readiness — 19 December 2026

| Product | Static/package evidence | Behavioral evidence | Status |
|---|---|---|---|
| TenderLens India 1.0.0 | MIT migration; free package rebuilt in CI | Historical Antigravity tests from 2 Dec 2026 only | Regional development package |
| ProofLoop 0.1.0 | Repository validator and ZIP packaging passed | 21 scenarios documented, NOT RUN | UNDER DEVELOPMENT |
| EvidenceBrief 0.1.0 | Repository validator and ZIP packaging passed | 18 scenarios documented, NOT RUN | UNDER DEVELOPMENT |
| InvoiceBridge AP 0.1.1 | Validator and package passed; helper suite 26/26 passed | AI skill behavior NOT RUN | UNDER DEVELOPMENT |
| SupplyChain Signal 0.1.0 | Validator and package passed; helper suite 27/27 passed | AI skill behavior NOT RUN | UNDER DEVELOPMENT |
| Agent Interop 0.1.0 | Validator and package passed | 15 scenarios documented, NOT RUN | UNDER DEVELOPMENT |

## Latest verification — current follow-up PR head

Current head: `3f5586b69ddf57029f88678c32de79aaae38692d`

- Quality CI: **SUCCESS** — [run #29](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486005009).
- CodeQL workflow: **SUCCESS** — [run #27](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486005038).
- Repository validator: 7 skills, 13 agents, 0 errors, 0 warnings.
- Factory: 16 passed; agent configs: 4 passed; catalog integrity: 9 passed; Claude export: 6 passed.
- InvoiceBridge: 26 helper tests passed; SupplyChain: 27 helper tests passed.
- All seven packages built; artifact ID `17308693937`, expires 18 January 2027.
- PromptFoundry behavior and live Claude runtime execution remain NOT RUN.

A successful CodeQL workflow does not certify absence of security alerts. Review the current Security alert inventory separately.

## CI evidence

- Quality CI: SUCCESS — commit `7908f84cc4872bb4fdb3e65366c840a219577ac2`, run [50482274906](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482274906).
- CodeQL Security Analysis: SUCCESS — run [50482274918](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50482274918).
- Factory regression: 16 passed.
- InvoiceBridge AP helper: 26 passed.
- SupplyChain Signal helper: 27 passed.
- Six initial standalone skill ZIPs were built with their own MIT LICENSE files and SHA-256 sidecars. PromptFoundry was added after that artifact.
- Combined CI artifact: `karyapilot-free-open-skill-packages`, expires 18 January 2027.

## PromptFoundry — follow-up release candidate

PromptFoundry adds original, human-centred prompt design and evaluation workflows. It is a seventh skill in the follow-up branch. Its documented 15 behavioral scenarios are **NOT RUN**. Claude Code export and configuration checks are static validation only, not live Claude Code execution.

## Free and open-source policy

All packages are distributed free under MIT. Sponsorship is optional and does not gate access or contributions. Any third-party model/API/hosting costs remain the user's/provider's responsibility.

## Remaining release gates

1. Execute ProofLoop, EvidenceBrief and Agent Interop behavioral suites in named runtimes.
2. Run AI skill-level behavior tests for InvoiceBridge and SupplyChain in intended clients.
3. Perform independent security, data-governance, domain and accessibility reviews where relevant.
4. Test each advertised runtime/client/model combination; do not infer support from file format.
5. Complete GitHub Sponsors account onboarding and enable repository Sponsorship if the owner wants the Sponsor button live.
6. Confirm native `main` branch protection in GitHub settings/API before merge.

A successful static/helper CI run does not mean all skills are production-ready or universally runtime-compatible.
