# InvoiceBridge AP JSON Input/Output Contract

## Input bundle

```json
{
  "policy": {
    "quantity_tolerance": 0,
    "unit_price_tolerance": 0,
    "amount_tolerance": 0,
    "currency_minor_units": 2
  },
  "invoice": {
    "supplier_id": "SUP-001",
    "invoice_number": "INV-1001",
    "invoice_date": "2026-12-01",
    "currency": "USD",
    "subtotal": 200.00,
    "tax": 20.00,
    "freight": 0,
    "discount": 0,
    "total": 220.00,
    "lines": [{"po_line_id":"10","sku":"SKU-A","unit":"EA","quantity":2,"unit_price":100.00,"tax_rate":10,"line_total":220.00}]
  },
  "purchase_order": {
    "po_number":"PO-9001",
    "supplier_id":"SUP-001",
    "currency":"USD",
    "lines":[{"po_line_id":"10","sku":"SKU-A","unit":"EA","ordered_quantity":2,"unit_price":100.00,"tax_rate":10}]
  },
  "receipts": [{"po_line_id":"10","accepted_quantity":2,"receipt_id":"GRN-88"}],
  "payments": [{"invoice_number":"INV-1001","currency":"USD","amount":220.00,"status":"SETTLED","reference":"PAY-77"}],
  "prior_invoices": []
}
```

The above is a schema example with synthetic identifiers. `policy` values are organization-approved inputs; do not silently assume they apply globally.

## Output contract

- `overall_status`: `MATCHED` | `EXCEPTIONS FOUND` | `INSUFFICIENT EVIDENCE`.
- `header_checks`: checks with field, invoice value, comparison value, status and evidence refs.
- `line_checks`: invoice line, PO line, ordered and accepted quantity, unit price, unit, tax and status.
- `payment_summary`: settled total, due/overpaid amount and currency, or missing evidence.
- `exceptions`: ID, category, severity, source IDs, observed variance, required action and owner.
- `limitations`: unverified authenticity, tax/legal interpretations, missing system integrations and human approval needs.
