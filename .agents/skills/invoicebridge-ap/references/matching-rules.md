# InvoiceBridge AP Matching Rules

- Match invoice to purchase order only when PO number and supplier ID match exactly.
- Match GRNs only when receipt ID is unique and PO number/supplier ID match invoice and PO.
- Receipt lines require exact PO line ID and unit. Reject duplicate receipt IDs and ambiguous PO line IDs.
- Match payments only by supplier ID + normalized invoice number + currency + unique payment reference.
- Count only SETTLED or CLEARED positive amounts. Exclude duplicate/missing references and non-positive records.
- Use organization-approved tolerances; default is exact equality. Negative invoice/receipt amounts require a separate credit-note/reversal workflow.
- Tax law and authenticity remain human-reviewed; no payment, ERP write, or bank action is performed.
