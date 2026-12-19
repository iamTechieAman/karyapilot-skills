# SupplyChain Signal

A free, open-source supplier, shipment and buyer-accepted delivery exception desk by KaryaPilot Labs.

## What it does

Reconciles user-provided purchase orders, supplier ASNs/dispatch notes, shipment milestones and buyer GRNs into a traceable exception register.

- Exact PO, supplier, shipment, receipt, PO-line and unit identity.
- Duplicate shipment/receipt identifiers excluded from totals.
- Wrong supplier, PO or shipment-linked GRNs excluded from accepted quantities.
- SKU/unit mismatches excluded from shipment quantity totals.
- Due-order OTIF denominator includes every valid due PO, including overdue/open orders; future-due orders are excluded.
- Stale-feed checks run only when a freshness threshold is supplied by policy.

## Deliberate boundaries

- No live carrier tracking, location feed, ETA prediction or global carrier network.
- No PO, inventory or ERP write.
- No automatic supplier/carrier email or freight booking.
- A carrier DELIVERED event is not buyer acceptance.
- No customs, safety, legal or supplier certification decision.

## Package

- SKILL.md — triggers, workflow and safety limits.
- references/ — matching rules and event model.
- assets/ — synthetic input and exception register template.
- scripts/reconcile_shipments.py — deterministic local JSON helper.
- tests/ — 33 documented synthetic scenarios and 27 helper tests (all passing in the latest CI run).

Sample GRNs require receipt ID, exact PO number, supplier ID, accepted time, and line PO IDs/units. If shipment_id is supplied, it must match a unique validated shipment for that PO.

Run the helper:

    python3 .agents/skills/supplychain-signal/scripts/reconcile_shipments.py .agents/skills/supplychain-signal/assets/sample-input.json

Version 0.1.0 — development package. 27 deterministic helper tests passed in CI; AI-agent behavior, live carrier integration and runtime compatibility have not been tested.

## License

MIT License. Free to use, modify, fork and redistribute.
