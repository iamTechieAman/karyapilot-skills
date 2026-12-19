# KaryaPilot Foundry — Installation and verification

The current implementation is proposed on the review branch feat/karyapilot-foundry-expansion. Review the GitHub pull request diff before merge. The existing proprietary LICENSE and TenderLens package remain unchanged.

## Local setup

    python3 -m pip install -r requirements-dev.txt
    python3 scripts/validate_repository.py
    python3 scripts/test_quality_tools.py
    python3 -m unittest discover -s .agents/skills/invoicebridge-ap/tests -p "test_*.py"
    python3 -m unittest discover -s .agents/skills/supplychain-signal/tests -p "test_*.py"

## New skill packages

- ProofLoop — AI-agent reliability and risk audit.
- EvidenceBrief — claim and source verification.
- InvoiceBridge AP — AP reconciliation helper and workflow.
- SupplyChain Signal — file-based supplier/shipment/receipt exception workflow.

## Packaging

    python3 scripts/package_skill.py .agents/skills/proofloop-agent-auditor --out dist
    python3 scripts/package_skill.py .agents/skills/evidencebrief --out dist
    python3 scripts/package_skill.py .agents/skills/invoicebridge-ap --out dist
    python3 scripts/package_skill.py .agents/skills/supplychain-signal --out dist

Each package includes a SHA-256 file. GitHub Actions also uploads the skill ZIPs as a workflow artifact.

## Runtime claims

Static/spec checks do not equal live runtime compatibility. ProofLoop and EvidenceBrief behavioral tests are not run. InvoiceBridge AP and SupplyChain Signal helper tests will be reported only after CI executes on the latest revision. No marketplace listing is published by this change.

## Release safety

Do not merge or publish while critical/high issues remain or behavioral evidence is missing. Keep LICENSE unchanged unless the owner separately decides otherwise.
