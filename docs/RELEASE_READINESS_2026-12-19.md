# KaryaPilot Release Readiness — 2026-12-19

| Product | Static package | Behavioral tests | Security review | Release status |
|---|---|---|---|---|
| TenderLens India 1.0.0 | Existing test results report PASS on 2026-12-02 synthetic Antigravity cases | Historical tests are recorded in repository | Historical static/security report exists; refresh before a new release | READY FOR REVIEW only after re-audit; marketplace publication not confirmed |
| ProofLoop 0.1.0 | Static checks run in this build | NOT RUN (21 scenarios documented) | Design-level controls documented; no independent runtime red team executed | UNDER DEVELOPMENT |
| EvidenceBrief 0.1.0 | Static checks run in this build | NOT RUN (18 scenarios documented) | Design-level controls documented; no independent runtime red team executed | UNDER DEVELOPMENT |
| InvoiceBridge AP 0.1.0 | Static checks run in this build | 9 helper unit tests PASS; skill behavior scenarios NOT RUN | Design-level controls documented; helper has no network or ERP write | UNDER DEVELOPMENT |

## Local build evidence

- `python3 scripts/validate_repository.py`: validates the three new skill packages and 13 optional workspace-agent frontmatter files in this build (the validator will also inspect TenderLens when run in the merged repository).
- `python3 scripts/test_quality_tools.py`: eight deterministic validator, agent-schema and packaging tests.
- `python3 scripts/package_skill.py`: ZIP integrity and traversal-safety checks for each product package.

These checks do not prove model behavior, runtime compatibility, factual accuracy, resistance to all prompt injection, or professional certification.

## Before publication

1. Run ProofLoop tests against a real, isolated, synthetic agent harness with no external credentials.
2. Run EvidenceBrief tests against source bundles with known exact-answer oracles, recording publication/event/effective dates.
3. Run InvoiceBridge skill-level cases in a controlled, synthetic AP workflow.
4. Perform independent reviewer passes and resolve Critical/High findings.
5. Confirm license and marketplace redistribution terms.
6. Verify a clean install in each advertised runtime; advertise only tested runtimes.
7. Produce a demo with synthetic data and get explicit approval before publishing.
