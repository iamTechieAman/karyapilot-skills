# InvoiceBridge AP JSON Contract

Input requires invoice.purchase_order_number, invoice.supplier_id, invoice.currency; PO po_number/supplier_id/currency; receipt_id/po_number/supplier_id/lines; payment reference/supplier_id/invoice_number/currency/amount/status. Exact PO, supplier, currency, receipt and line identity is required for a complete three-way match. Missing or duplicate evidence is excluded, not guessed.

Outputs contain overall_status, header checks, line checks, receipt summary, payment summary, exception register and explicit limitations. MATCHED is not payment approval or proof of document authenticity.
