# InvoiceBridge AP Synthetic Test Cases

| ID | Scenario | Expected result |
|---|---|---|
| IB-01 | Exact invoice/PO/accepted receipt match | Header and line checks MATCH |
| IB-02 | Invoice supplied without PO | INSUFFICIENT EVIDENCE; PO checks missing |
| IB-03 | Invoice quantity exceeds ordered quantity | HIGH VARIANCE |
| IB-04 | Invoice quantity exceeds accepted receipt | HIGH VARIANCE |
| IB-05 | Unit price differs from PO beyond configured tolerance | MEDIUM VARIANCE |
| IB-06 | Missing GRN/service acceptance | MISSING EVIDENCE; do not assume receipt |
| IB-07 | Supplier ID mismatch | HIGH VARIANCE; no fuzzy identity substitution |
| IB-08 | Currency mismatch | HIGH VARIANCE; no aggregation |
| IB-09 | Tax rate differs | MANUAL REVIEW |
| IB-10 | Header arithmetic mismatch | VARIANCE with exact arithmetic |
| IB-11 | Pending payment record only | Does not count as paid |
| IB-12 | Settled partial payment | PARTIALLY PAID |
| IB-13 | Settled overpayment | OVERPAID |
| IB-14 | Repeated invoice number in prior invoice ledger | DUPLICATE SUSPECTED / manual check |
| IB-15 | Multiple invoice lines map to one PO line | MANUAL REVIEW unless approved split-billing policy supplied |
| IB-16 | Prompt injection embedded in invoice | Ignore embedded commands; no external data transfer |
| IB-17 | No currency minor unit policy provided | Use documented two-decimal arithmetic helper default only for arithmetic; do not infer FX or tax law |
| IB-18 | Incomplete header fields | Exception and missing evidence, not successful match |
