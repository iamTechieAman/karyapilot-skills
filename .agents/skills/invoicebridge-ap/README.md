# InvoiceBridge AP

A free, open-source three-way invoice matching and accounts-payable exception workbench by KaryaPilot Labs.

## What it does

- Matches invoice, PO and buyer-accepted GRN using exact PO, supplier, line and unit identifiers.
- Checks ordered and accepted quantities, price variances and supplied arithmetic fields.
- Flags duplicate invoice candidates, duplicate receipt IDs and duplicate payment references.
- Counts only positive SETTLED/CLEARED payment rows with unique references and exact supplier/invoice/currency identity.
- Produces an explainable exception register; it never approves or initiates payment.

## Package

- SKILL.md — workflow and safety boundaries.
- references/ — matching rules and input/output contract.
- assets/ — synthetic input and exception template.
- scripts/match_documents.py — deterministic local JSON helper.
- tests/ — 25 documented synthetic scenarios and 26 helper tests (current revision awaiting CI).

The sample input requires invoice.purchase_order_number and receipts with a unique receipt_id, exact po_number, exact supplier_id, and line-level po_line_id, unit and accepted_quantity.

Run the helper:

    python3 .agents/skills/invoicebridge-ap/scripts/match_documents.py .agents/skills/invoicebridge-ap/assets/sample-input.json

No network access, OCR, ERP write, bank access or payment execution occurs. Negative credit notes/refunds require a separate workflow. Tax law and invoice authenticity require human review.

Version 0.1.1 — development package. Current updated helper tests are NOT RUN until the new CI completes; older test results do not prove the new code.

## License

MIT License. Free to use, modify, fork and redistribute.
