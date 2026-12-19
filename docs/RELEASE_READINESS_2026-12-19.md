# KaryaPilot Release Readiness — 19 December 2026

| Product | Static/package evidence | Behavioral evidence | Status |
|---|---|---|---|
| TenderLens India 1.0.0 | MIT migration; free package rebuilt in CI | Historical Antigravity tests from 2 Dec 2026 only | Regional development package |
| ProofLoop 0.1.0 | Repository validator and ZIP packaging passed | 21 scenarios documented, NOT RUN | UNDER DEVELOPMENT |
| EvidenceBrief 0.1.0 | Repository validator and ZIP packaging passed | 18 scenarios documented, NOT RUN | UNDER DEVELOPMENT |
| InvoiceBridge AP 0.1.1 | Validator and package passed; helper suite 26/26 passed | AI skill behavior NOT RUN | UNDER DEVELOPMENT |
| SupplyChain Signal 0.1.0 | Validator and package passed; helper suite 27/27 passed | AI skill behavior NOT RUN | UNDER DEVELOPMENT |
| Agent Interop 0.1.0 | Validator and package passed | 15 scenarios documented, NOT RUN | UNDER DEVELOPMENT |
| PromptFoundry 0.1.0 | Validator and package passed; Claude export static tests passed | 15 scenarios documented, NOT RUN | UNDER DEVELOPMENT |

## Latest verification — merged main release

- Current main commit: `f7adbf95ff0a51f2b53b07b740c62a1d479047ee`.
- PR #1 (global/open-source expansion) and PR #3 (PromptFoundry/Claude export) are merged.
- Quality CI: **SUCCESS** — [PR #3 head run #31](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486159906).
- CodeQL: **SUCCESS** — [PR #3 head run #29](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486159908).
- Current main push Quality CI: **SUCCESS** — [run #34](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486546424).
- Current main push CodeQL: **SUCCESS** — [run #32](https://github.com/iamTechieAman/karyapilot-skills/actions/runs/50486546441).
- Validator: 7 skills, 13 agents, 0 errors, 0 warnings.
- Factory: 16 passed; agent configs: 4 passed; catalogue: 9 passed; Claude export: 6 passed.
- InvoiceBridge: 26 helper tests passed; SupplyChain: 27 helper tests passed.
- All seven package ZIPs built on the fully inspected PR run; artifact ID `17309102634`, expires 18 January 2027.
- Current main-push artifact: ID `17308673239`, digest `sha256:c6cbabb3f04f2d40cc8a013c78b447b4e2b5cc8644b35d00410e4ffa478f36b9`, expires 18 January 2027.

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
6. Configure and verify native `main` branch protection before future production merges; current state remains NOT CONFIRMED.

A successful static/helper CI run does not mean all skills are production-ready or universally runtime-compatible.
