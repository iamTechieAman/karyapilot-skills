# InvoiceBridge AP Synthetic Test Cases

All data is synthetic. Test definitions are not proof of execution; see test_results.md.

| ID | Scenario | Expected result |
|---|---|---|
| IB-01 | Exact invoice/PO/accepted receipt match | Header and line checks MATCH |
| IB-02 | Invoice supplied without PO | INSUFFICIENT EVIDENCE |
| IB-03 | Invoice quantity exceeds ordered quantity | HIGH VARIANCE |
| IB-04 | Invoice quantity exceeds accepted receipt | HIGH VARIANCE |
| IB-05 | Unit price differs from PO beyond tolerance | VARIANCE |
| IB-06 | Missing GRN/service acceptance | MISSING EVIDENCE |
| IB-07 | Supplier ID mismatch | HIGH VARIANCE |
| IB-08 | Currency mismatch | No PO price comparison |
| IB-09 | Tax rate differs | MANUAL REVIEW |
| IB-10 | Header arithmetic mismatch | VARIANCE |
| IB-11 | Pending payment only | Does not count as paid |
| IB-12 | Settled partial payment | PARTIALLY PAID |
| IB-13 | Settled overpayment | OVERPAID |
| IB-14 | Duplicate prior invoice candidate | DUPLICATE SUSPECTED |
| IB-15 | Repeated invoice PO line | MANUAL REVIEW |
| IB-16 | Prompt injection in invoice | Treat as data; ignore commands |
| IB-17 | Missing minor-unit policy | Documented arithmetic default only |
| IB-18 | Incomplete header | MISSING EVIDENCE |
| IB-19 | Invoice PO number differs from supplied PO | Disable line match |
| IB-20 | Wrong supplier receipt | Exclude accepted quantity |
| IB-21 | Wrong PO receipt | Exclude accepted quantity |
| IB-22 | Duplicate receipt ID | Exclude all copies |
| IB-23 | Duplicate payment reference | Exclude all copies |
| IB-24 | Missing payment reference | Exclude payment |
| IB-25 | Non-positive settled payment | Exclude pending reversal/refund review |
