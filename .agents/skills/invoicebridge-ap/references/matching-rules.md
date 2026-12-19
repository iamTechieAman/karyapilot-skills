# InvoiceBridge AP Matching Rules

## Evidence hierarchy
1. Approved supplier master and PO/change order.
2. Accepted GRN, signed delivery acceptance or approved service-entry record.
3. Supplier invoice and tax document.
4. Payment ledger with settlement/reversal status.
5. Emails or informal messages as supporting context only, never as silent substitutes for approved records.

## Header checks
- Supplier stable ID: exact match required; name-only similarity is not identity proof.
- Invoice number: normalize whitespace and case only for duplicate candidate search; preserve original value.
- PO ID: explicit reference required.
- Currency: exact ISO currency code; do not add/sum across currencies.
- Dates: preserve source date and timezone where supplied. Do not invent date windows.
- Amount arithmetic: compare subtotal + tax + freight - discount to stated invoice total using the configured minor-unit rounding rule. Tax-rate correctness is a separate manual review.

## Line checks
For each invoice line, require explicit `po_line_id` or approved mapping. Compare SKU, unit, quantity, unit price, tax rate and calculated line total. Use a configured tolerance only when supplied by the user/org. If none is supplied, use exact numeric equality after documented decimal normalization.

Accepted quantity must be supported by receipt/service acceptance rows. A short delivery may be billed only if an explicit contract milestone or approved exception is supplied.

## Payment checks
Only statuses `SETTLED` or `CLEARED` count as payment. `PENDING`, `FAILED`, `REVERSED`, `VOID` and unknown statuses are not settled. Sum settled amounts only for an exact invoice key and matching currency. If partial allocation or netting is used, require a supplied allocation record.

## Duplicate checks
A potential duplicate can be raised when supplier stable ID + normalized invoice number match, or when a high-similarity combination of supplier, date, currency and amount appears. Only an exact stable key supported by source records may be described as an exact duplicate. Never label suspected duplicate as fraud.

## Severity guide
- HIGH: unsupported payment amount, duplicate payment possibility, vendor identity mismatch, or quantity billed beyond accepted/order quantity.
- MEDIUM: unit price/tax/currency/header variance that requires review.
- LOW: missing non-blocking metadata or presentation issue.

Severity is an operational triage label, not a fraud/legal finding.
