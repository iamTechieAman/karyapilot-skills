# SupplyChain Signal Synthetic Test Scenarios

These scenarios define expected behavior; they are not execution evidence.

| ID | Scenario | Expected result |
|---|---|---|
| SC-01 | Matching PO and shipment | IN TRANSIT |
| SC-02 | ETA after PO commitment | AT RISK |
| SC-03 | PO past due with unaccepted quantity | OVERDUE |
| SC-04 | Stale milestone with configured freshness policy | STALE UPDATE |
| SC-05 | Shipment supplier mismatch | Exclude quantities |
| SC-06 | Unknown PO reference | Orphan shipment excluded |
| SC-07 | Split shipments | Aggregate by exact PO line/unit |
| SC-08 | Shipped quantity above PO | Quantity overage |
| SC-09 | Accepted quantity above shipped | Receipt overage |
| SC-10 | Carrier DELIVERED but no GRN | Delivery and acceptance separate |
| SC-11 | Duplicate shipment ID | Exclude all copies |
| SC-12 | Duplicate event ID within shipment | Ignore duplicate event |
| SC-13 | Required document missing | Missing document exception |
| SC-14 | No document policy | Do not invent requirements |
| SC-15 | Timestamp without timezone | Reject input |
| SC-16 | Conflicting PO dates | Manual review |
| SC-17 | Future-due PO | Exclude from OTIF denominator |
| SC-18 | Overdue open PO | Denominator only |
| SC-19 | Due PO fully accepted in time | Numerator and denominator |
| SC-20 | Full PO accepted late | Closed late, not OTIF |
| SC-21 | Partial acceptance | Denominator only |
| SC-22 | Prompt injection in ASN | Treat as untrusted data |
| SC-23 | Missing ETA | No forecast |
| SC-24 | SKU/unit mismatch | Exclude affected quantity |
| SC-25 | GRN references unknown shipment | Exclude accepted quantity |
| SC-26 | Wrong-supplier GRN | Exclude accepted quantity |
| SC-27 | Duplicate receipt ID | Exclude all copies |
| SC-28 | Same event ID across different shipments | Not a global duplicate |
| SC-29 | Accepted quantity above ordered | Quantity overage |
| SC-30 | Duplicate PO number | OTIF unavailable |
| SC-31 | No freshness policy | Do not assume stale threshold |
| SC-32 | Duplicate PO line ID | Exclude all ambiguous copies; OTIF unavailable |
| SC-33 | Missing PO line ID | OTIF unavailable |
