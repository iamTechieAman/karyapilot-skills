# InvoiceBridge AP JSON Input/Output Contract

The sample identifiers below are synthetic. Tolerances are explicit organization policy inputs; defaults are exact equality, not industry advice.

## Input fields

- policy: quantity_tolerance, unit_price_tolerance, amount_tolerance, currency_minor_units.
- invoice: supplier_id, invoice_number, currency, header totals and lines.
- purchase_order: po_number, supplier_id, currency and PO lines.
- receipts: PO line ID, accepted quantity and receipt ID.
- payments: supplier_id, invoice_number, currency, amount and settlement status.
- prior_invoices: supplier ID and invoice number.

Invoice line arithmetic may include line_net_amount, line_tax_amount and line_gross_amount. These are checked only when supplied.

## Output contract

- overall_status: MATCHED | EXCEPTIONS FOUND | INSUFFICIENT EVIDENCE.
- header_checks: supplier and currency status.
- line_checks: PO line mapping, ordered/accepted quantities, unit price and arithmetic.
- payment_summary: settled, outstanding and overpaid amounts; currency; excluded-record counts.
- exceptions: stable ID, category, severity, source references, observed and expected values.
- limitations: authenticity, tax/professional review, missing source records and required human approvals.

## Payment identity rule

A payment row counts only when supplier ID, normalized invoice number and currency all match. Rows with missing or mismatched supplier identifiers are excluded and reported. Only SETTLED and CLEARED statuses count as paid.
