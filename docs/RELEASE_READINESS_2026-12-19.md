# KaryaPilot Release Readiness — 19 December 2026

| Product | Current repository/static state | Behavioral evidence | Status |
|---|---|---|---|
| TenderLens India 1.0.0 | MIT migration staged; package ZIP removed from source until regenerated | Historical Antigravity tests from 2 Dec 2026 only | Regional development package |
| ProofLoop 0.1.0 | Static package checks pending new-branch CI | 21 scenarios documented, NOT RUN | UNDER DEVELOPMENT |
| EvidenceBrief 0.1.0 | Static package checks pending new-branch CI | 18 scenarios documented, NOT RUN | UNDER DEVELOPMENT |
| InvoiceBridge AP 0.1.1 | Identity/receipt/payment controls changed | Current helper tests NOT RUN pending CI | UNDER DEVELOPMENT |
| SupplyChain Signal 0.1.0 | GRN/shipment identity and OTIF safeguards changed | Current helper tests NOT RUN pending CI | UNDER DEVELOPMENT |
| Agent Interop 0.1.0 | New portable runtime compatibility skill | 15 scenarios documented, NOT RUN | UNDER DEVELOPMENT |

## Free and open-source policy

All packages are distributed free under MIT. Sponsorship is optional and does not gate access or contributions. Any third-party model/API/hosting costs remain the user's/provider's responsibility.

## Current verification gates

1. Current commit must pass repository static validator and factory regression tests.
2. Deterministic helpers must pass current revision tests.
3. All six packages must build reproducibly and pass ZIP integrity checks.
4. ProofLoop/EvidenceBrief/Agent Interop behavioral suites must execute in named runtime(s).
5. Independent security, data-governance, domain and accessibility review must be recorded where relevant.
6. Sponsorship and marketplace feature settings must be confirmed separately from repository file configuration.
7. Native main-branch protection must be confirmed in GitHub settings/API before merge.

Previous CI results from older commits are historical evidence only and do not verify the current open-source migration.
