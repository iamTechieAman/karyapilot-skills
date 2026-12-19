# InvoiceBridge AP

Three-way invoice matching and accounts-payable exception workbench by KaryaPilot Labs.

- SKILL.md: workflow and safety boundaries.
- references/: matching rules and input/output contract.
- assets/: synthetic input and exception template.
- scripts/match_documents.py: deterministic local JSON helper.
- tests/: 18 synthetic behavior scenarios and 19 deterministic helper tests.

Run the helper:

    python3 .agents/skills/invoicebridge-ap/scripts/match_documents.py .agents/skills/invoicebridge-ap/assets/sample-input.json

No network access, ERP write, bank access or payment execution occurs.

Version 0.1.1 — development package. External agent skill behavior remains NOT RUN.
