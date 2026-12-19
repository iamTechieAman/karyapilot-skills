# SupplyChain Signal

Supplier, shipment and accepted-delivery exception desk by KaryaPilot Labs.

## What it does

Reconciles user-provided purchase orders, supplier ASNs/dispatch notes, shipment milestone exports and accepted GRNs into a traceable exception register. It is designed for teams relying on spreadsheets and exported documents rather than a unified tracking layer.

## Deliberate boundaries

- No live carrier tracking, location feed, ETA prediction or global carrier network.
- No PO, inventory or ERP write.
- No automatic supplier or carrier email.
- A carrier DELIVERED event is not buyer acceptance; a GRN/accepted receipt is tracked separately.
- OTIF uses every PO due by the as-of timestamp in the denominator, including overdue/open POs; future-due POs are excluded.

## Package

- SKILL.md — triggers, workflow and safety limits.
- references/ — matching rules, event model and input/output guidance.
- assets/ — synthetic input and exception register template.
- scripts/reconcile_shipments.py — deterministic local JSON helper.
- tests/ — synthetic QA cases and helper unit tests.

Run the helper with:

    python3 .agents/skills/supplychain-signal/scripts/reconcile_shipments.py .agents/skills/supplychain-signal/assets/sample-input.json

Version 0.1.0 — development package. Behavioral agent-runtime validation is not yet run.
