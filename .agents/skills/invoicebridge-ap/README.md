# InvoiceBridge AP

Three-way invoice matching and accounts-payable exception workbench by KaryaPilot Labs.

## Package contents
- `SKILL.md`: core workflow and safety boundaries.
- `references/matching-rules.md`: exact matching and exception rules.
- `references/input-output-schema.md`: normalized JSON contract and output contract.
- `assets/sample-input.json`: synthetic invoice/PO/receipt/payment bundle.
- `assets/ap-exception-template.csv`: reusable exception queue.
- `scripts/match_documents.py`: deterministic local matching helper.
- `tests/`: test cases and unit tests with synthetic data.

## Run helper

```bash
python3 .agents/skills/invoicebridge-ap/scripts/match_documents.py .agents/skills/invoicebridge-ap/assets/sample-input.json
```

No network access, ERP write, bank access or payment execution occurs.

Version `0.1.0` — development package. Runtime/behavioral validation in external agents remains NOT RUN.
