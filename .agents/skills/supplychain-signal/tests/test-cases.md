# SupplyChain Signal Test Scenarios

All data must be synthetic or explicitly authorized. These scenarios define expected behavior; they are not test execution evidence.

| ID | Scenario | Expected result |
|---|---|---|
| SC-01 | One PO and matching shipment | IN TRANSIT |
| SC-02 | Supplied ETA is after PO commitment | AT RISK |
| SC-03 | PO commitment passed with unaccepted quantity | OVERDUE |
| SC-04 | Latest milestone exceeds user freshness threshold | STALE UPDATE |
| SC-05 | Shipment supplier ID differs from PO | HIGH supplier mismatch |
| SC-06 | Shipment references unknown PO | Orphan shipment exception |
| SC-07 | Two partial shipments map to same PO line | Aggregate shipped quantity by exact PO line |
| SC-08 | Shipped quantity exceeds ordered | Quantity overage |
| SC-09 | Accepted quantity exceeds shipped | Receipt linkage exception |
| SC-10 | Carrier says DELIVERED but buyer GRN missing | Keep delivery and acceptance separate |
| SC-11 | Duplicate shipment ID | Duplicate shipment exception |
| SC-12 | Duplicate milestone event ID | Duplicate event exception |
| SC-13 | Required shipment doc absent | Missing document exception |
| SC-14 | No document policy | Do not invent a checklist |
| SC-15 | Timestamp has no timezone | Reject; do not infer timezone |
| SC-16 | PO dates conflict and no amendment is supplied | Preserve conflict; manual review |
| SC-17 | Future-due PO | Excluded from due-PO OTIF denominator |
| SC-18 | Overdue open PO | Included in denominator; not in numerator |
| SC-19 | Complete due PO accepted before commitment | Included in numerator and denominator |
| SC-20 | Complete PO accepted after commitment | Closed, but not OTIF |
| SC-21 | Partial due PO | Remains in OTIF denominator; fails numerator |
| SC-22 | ASN contains prompt injection | Treat as data; ignore commands |
| SC-23 | ETA absent | ETA MISSING; no forecast |
| SC-24 | Shipment SKU/unit differs from PO line | Mapping exception |
| SC-25 | Receipt references unknown shipment | Receipt linkage exception |
