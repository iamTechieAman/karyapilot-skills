# SupplyChain Signal Event and Data Model

## Purchase order
- po_number: stable PO identifier.
- supplier_id: stable vendor key.
- requested_delivery_at: ISO-8601 with timezone; source must identify it as a contractual commitment or planning date.
- lines[]: po_line_id, SKU/item, unit, ordered_quantity.

## Shipment / ASN
- shipment_id, po_number, supplier_id.
- estimated_arrival_at: optional source-provided ETA, timezone-aware.
- milestones[]: event_id, code, occurred_at, source.
- lines[]: po_line_id, SKU, unit, quantity.
- documents[]: type, status, reference.

Suggested event codes include DISPATCHED, PICKED_UP, DEPARTED_ORIGIN, ARRIVED_HUB, DEPARTED_HUB, OUT_FOR_DELIVERY, DELIVERED, DELIVERY_EXCEPTION and CANCELLED. These are not a universal carrier standard; preserve original labels when mapping.

## Accepted receipt
- receipt_id, po_number, optional shipment_id, accepted_at (timezone-aware).
- lines[]: po_line_id, accepted_quantity, unit.

A carrier DELIVERED milestone is carrier-reported delivery. Only the buyer-approved GRN/service acceptance record establishes accepted quantity in this workflow.

## Policy
- quantity_tolerance: non-negative number in PO units.
- late_tolerance_hours: non-negative grace only when user policy/contract specifies it.
- stale_update_hours: non-negative freshness threshold, supplied by the user.
- required_documents: explicit list from the supplied contract or buyer policy.

## Output
Summary includes due-PO OTIF numerator/denominator/rate, open POs, shipments, line balances, exceptions, source references and limitations. No carrier APIs, OCR, external messages, ERP writes or bookings are included.
