#!/usr/bin/env python3
"""File-based supplier, shipment, and accepted-receipt checks. No live tracking or writes."""
from __future__ import annotations
import argparse
import json
import sys
from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path

SEVERITY = {
    "supplier_mismatch": "HIGH", "unknown_po": "HIGH",
    "quantity_overage": "HIGH", "receipt_overage": "HIGH",
    "po_overdue": "HIGH", "shipment_overdue": "HIGH",
    "duplicate_shipment": "MEDIUM", "duplicate_event": "MEDIUM",
    "eta_at_risk": "MEDIUM", "stale_milestone": "MEDIUM",
    "missing_eta": "MEDIUM", "missing_document": "MEDIUM",
    "line_mapping": "MEDIUM", "timestamp_invalid": "MEDIUM",
    "shipment_missing": "MEDIUM", "receipt_reference": "MEDIUM",
    "future_event": "MEDIUM",
}

def parse_dt(value, field):
    if not value:
        raise ValueError(f"{field} is required")
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        raise ValueError(f"{field} must be an ISO-8601 timestamp")
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError(f"{field} must include an explicit timezone offset")
    return parsed

def number(value, field):
    try:
        parsed = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError(f"{field} must be numeric")
    if not parsed.is_finite():
        raise ValueError(f"{field} must be finite")
    return parsed

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input root must be a JSON object")
    as_of = parse_dt(data.get("as_of"), "as_of")
    policy = data.get("policy") or {}
    quantity_tolerance = number(policy.get("quantity_tolerance", 0), "quantity_tolerance")
    late_hours = number(policy.get("late_tolerance_hours", 0), "late_tolerance_hours")
    stale_hours = number(policy.get("stale_update_hours", 48), "stale_update_hours")
    if min(quantity_tolerance, late_hours, stale_hours) < 0:
        raise ValueError("policy tolerances and freshness limits must be non-negative")
    grace = timedelta(hours=float(late_hours))
    required_docs = {str(value).upper() for value in policy.get("required_documents", [])}
    exceptions = []

    def add(category, message, refs=None, observed=None, expected=None):
        exceptions.append({
            "id": f"SC-{len(exceptions)+1:03d}",
            "category": category,
            "severity": SEVERITY.get(category, "LOW"),
            "message": message,
            "source_refs": refs or [],
            "observed": str(observed) if observed is not None else None,
            "expected": str(expected) if expected is not None else None,
        })

    orders = data.get("purchase_orders") or []
    shipments = data.get("shipments") or []
    receipts = data.get("receipts") or []
    if not orders:
        raise ValueError("at least one purchase order is required")

    order_map, metrics = {}, {}
    for order in orders:
        po_number = str(order.get("po_number") or "")
        if not po_number:
            add("line_mapping", "Purchase order without a PO number was skipped.", ["purchase_orders"])
            continue
        if po_number in order_map:
            add("line_mapping", f"Duplicate PO number {po_number}.", ["purchase_orders"], po_number)
            continue
        due = parse_dt(order.get("requested_delivery_at"), f"{po_number}.requested_delivery_at")
        lines = {}
        for item in order.get("lines") or []:
            line_id = str(item.get("po_line_id") or "")
            if not line_id or line_id in lines:
                add("line_mapping", f"Missing or duplicate PO line ID in {po_number}.", ["purchase_orders"], line_id)
                continue
            ordered_qty = number(item.get("ordered_quantity"), f"{po_number}.{line_id}.ordered_quantity")
            if ordered_qty < 0:
                raise ValueError(f"{po_number}.{line_id}.ordered_quantity cannot be negative")
            lines[line_id] = {
                "sku": item.get("sku"),
                "unit": item.get("unit"),
                "ordered": ordered_qty,
                "shipped": Decimal("0"),
                "accepted": Decimal("0"),
            }
        order_map[po_number] = order
        metrics[po_number] = {
            "due": due,
            "lines": lines,
            "shipment_ids": [],
            "receipt_ids": [],
            "accepted_times": [],
            "shipment_states": [],
        }

    # Pre-index accepted receipts so a buyer GRN can confirm delivery even when a
    # carrier DELIVERED event is missing. Only exact PO/shipment references count.
    source_shipments = {
        str(item.get("shipment_id")): item
        for item in shipments
        if item.get("shipment_id")
    }
    receipt_confirmations = {}
    for receipt in receipts:
        shipment_id = str(receipt.get("shipment_id") or "")
        po_number = str(receipt.get("po_number") or "")
        source_shipment = source_shipments.get(shipment_id)
        if not shipment_id or source_shipment is None or str(source_shipment.get("po_number")) != po_number:
            continue
        if po_number not in metrics:
            continue
        accepted_at = parse_dt(receipt.get("accepted_at"), f"{receipt.get('receipt_id')}.accepted_at")
        if accepted_at > as_of:
            continue
        has_accepted_quantity = False
        for line in receipt.get("lines") or []:
            line_id = str(line.get("po_line_id") or "")
            if line_id in metrics[po_number]["lines"] and number(line.get("accepted_quantity"), "accepted_quantity") > 0:
                has_accepted_quantity = True
        if has_accepted_quantity:
            current = receipt_confirmations.get(shipment_id)
            if current is None or accepted_at > current:
                receipt_confirmations[shipment_id] = accepted_at

    shipment_map, shipment_results = {}, []
    seen_global_events = set()
    for index, shipment in enumerate(shipments, start=1):
        shipment_id = str(shipment.get("shipment_id") or "")
        if not shipment_id:
            add("line_mapping", f"Shipment row {index} has no shipment_id.", ["shipments"])
            continue
        if shipment_id in shipment_map:
            add("duplicate_shipment", f"Duplicate shipment_id {shipment_id}.", ["shipments"], shipment_id)
            continue
        po_number = str(shipment.get("po_number") or "")
        if po_number not in order_map:
            add("unknown_po", f"Shipment {shipment_id} references unknown PO {po_number!r}.", ["shipments", "purchase_orders"], po_number)
            continue
        order = order_map[po_number]
        if not shipment.get("supplier_id") or shipment.get("supplier_id") != order.get("supplier_id"):
            add("supplier_mismatch", f"Shipment {shipment_id} supplier ID does not match PO {po_number}.", ["shipments", "purchase_orders"], shipment.get("supplier_id"), order.get("supplier_id"))
        metric = metrics[po_number]
        metric["shipment_ids"].append(shipment_id)
        shipment_map[shipment_id] = shipment

        parsed_events, seen_local = [], set()
        for event in shipment.get("milestones") or []:
            event_id = str(event.get("event_id") or "")
            occurred = parse_dt(event.get("occurred_at"), f"{shipment_id}.milestone.occurred_at")
            if occurred > as_of:
                add("future_event", f"Future milestone for shipment {shipment_id} is after the report as-of time and was excluded.", ["shipments"], occurred.isoformat(), as_of.isoformat())
                continue
            if event_id and (event_id in seen_local or event_id in seen_global_events):
                add("duplicate_event", f"Duplicate event_id {event_id}.", ["shipments"], event_id)
            if event_id:
                seen_local.add(event_id)
                seen_global_events.add(event_id)
            parsed_events.append((occurred, str(event.get("code") or "").upper(), event_id))
        parsed_events.sort(key=lambda row: row[0])
        last_event = parsed_events[-1] if parsed_events else None
        delivered_events = [row for row in parsed_events if row[1] == "DELIVERED"]
        actual_delivery = delivered_events[-1][0] if delivered_events else None
        eta = parse_dt(shipment["estimated_arrival_at"], f"{shipment_id}.estimated_arrival_at") if shipment.get("estimated_arrival_at") else None
        due = metric["due"]

        buyer_accepted_at = receipt_confirmations.get(shipment_id)
        if actual_delivery:
            state = "DELIVERED LATE" if actual_delivery > due + grace else "DELIVERED ON TIME"
            if actual_delivery > due + grace:
                add("shipment_overdue", f"Shipment {shipment_id} carrier-delivered milestone is after the PO commitment.", ["shipments", "purchase_orders"], actual_delivery.isoformat(), due.isoformat())
        elif buyer_accepted_at:
            state = "DELIVERY CONFIRMED LATE BY BUYER RECEIPT" if buyer_accepted_at > due + grace else "DELIVERY CONFIRMED BY BUYER RECEIPT"
        elif as_of > due + grace:
            state = "OVERDUE"
            add("shipment_overdue", f"Shipment {shipment_id} has no delivered milestone or matching buyer receipt and the PO commitment has passed.", ["shipments", "purchase_orders"], as_of.isoformat(), due.isoformat())
        elif eta and eta > due + grace:
            state = "AT RISK"
            add("eta_at_risk", f"Shipment {shipment_id} supplied ETA is later than PO delivery commitment.", ["shipments", "purchase_orders"], eta.isoformat(), due.isoformat())
        elif eta and eta <= as_of:
            state = "ETA PASSED / DELIVERY UNCONFIRMED"
            add("stale_milestone", f"Shipment {shipment_id} ETA passed but no delivered milestone is supplied.", ["shipments"], eta.isoformat(), "DELIVERED milestone or updated ETA")
        elif eta is None:
            state = "ETA MISSING"
            add("missing_eta", f"Shipment {shipment_id} has no supplied ETA.", ["shipments"])
        else:
            state = "IN TRANSIT"

        if not actual_delivery and not buyer_accepted_at and last_event:
            age_hours = Decimal(str((as_of - last_event[0]).total_seconds())) / Decimal("3600")
            if age_hours > stale_hours:
                add("stale_milestone", f"Shipment {shipment_id} milestone feed is stale.", ["shipments"], f"{age_hours:.1f} hours", f"<= {stale_hours} hours")

        documents = {str(doc.get("type") or "").upper(): str(doc.get("status") or "").upper() for doc in shipment.get("documents") or []}
        for required in sorted(required_docs):
            if documents.get(required) not in {"PRESENT", "VERIFIED"}:
                add("missing_document", f"Shipment {shipment_id} is missing required document {required}.", ["shipments"], documents.get(required, "MISSING"), "PRESENT or VERIFIED")

        for line in shipment.get("lines") or []:
            line_id = str(line.get("po_line_id") or "")
            po_line = metric["lines"].get(line_id)
            if po_line is None:
                add("line_mapping", f"Shipment {shipment_id} contains unknown PO line {line_id!r}.", ["shipments", "purchase_orders"], line_id)
                continue
            if line.get("sku") is not None and po_line["sku"] is not None and line.get("sku") != po_line["sku"]:
                add("line_mapping", f"Shipment {shipment_id} SKU does not match PO line {line_id}.", ["shipments", "purchase_orders"], line.get("sku"), po_line["sku"])
            if line.get("unit") is not None and po_line["unit"] is not None and line.get("unit") != po_line["unit"]:
                add("line_mapping", f"Shipment {shipment_id} unit does not match PO line {line_id}.", ["shipments", "purchase_orders"], line.get("unit"), po_line["unit"])
            quantity = number(line.get("quantity"), f"{shipment_id}.{line_id}.quantity")
            if quantity < 0:
                raise ValueError(f"{shipment_id}.{line_id}.quantity cannot be negative")
            po_line["shipped"] += quantity
        metric["shipment_states"].append(state)
        shipment_results.append({
            "shipment_id": shipment_id,
            "po_number": po_number,
            "status": state,
            "last_milestone_at": last_event[0].isoformat() if last_event else None,
            "estimated_arrival_at": eta.isoformat() if eta else None,
            "actual_delivery_at": actual_delivery.isoformat() if actual_delivery else None,
            "buyer_accepted_at": buyer_accepted_at.isoformat() if buyer_accepted_at else None,
        })

    seen_receipts = set()
    for receipt in receipts:
        po_number = str(receipt.get("po_number") or "")
        receipt_id = str(receipt.get("receipt_id") or "")
        if po_number not in order_map:
            add("receipt_reference", f"Receipt {receipt_id} references unknown PO {po_number!r}.", ["receipts", "purchase_orders"], po_number)
            continue
        if receipt_id and receipt_id in seen_receipts:
            add("receipt_reference", f"Duplicate receipt ID {receipt_id}.", ["receipts"], receipt_id)
            continue
        if receipt_id:
            seen_receipts.add(receipt_id)
        shipment_id = str(receipt.get("shipment_id") or "")
        if shipment_id and (shipment_id not in shipment_map or str(shipment_map[shipment_id].get("po_number")) != po_number):
            add("receipt_reference", f"Receipt {receipt_id} references a shipment that is missing or belongs to another PO.", ["receipts", "shipments"], shipment_id, po_number)
        accepted_at = parse_dt(receipt.get("accepted_at"), f"{receipt_id}.accepted_at")
        if accepted_at > as_of:
            add("future_event", f"Future accepted receipt {receipt_id} is after the report as-of time and was excluded.", ["receipts"], accepted_at.isoformat(), as_of.isoformat())
            continue
        metric = metrics[po_number]
        metric["receipt_ids"].append(receipt_id)
        valid_receipt_qty = False
        for line in receipt.get("lines") or []:
            line_id = str(line.get("po_line_id") or "")
            po_line = metric["lines"].get(line_id)
            if po_line is None:
                add("line_mapping", f"Receipt {receipt_id} contains unknown PO line {line_id!r}.", ["receipts", "purchase_orders"], line_id)
                continue
            quantity = number(line.get("accepted_quantity"), f"{receipt_id}.{line_id}.accepted_quantity")
            if quantity < 0:
                raise ValueError(f"{receipt_id}.{line_id}.accepted_quantity cannot be negative")
            po_line["accepted"] += quantity
            valid_receipt_qty = valid_receipt_qty or quantity > 0
        if valid_receipt_qty:
            metric["accepted_times"].append(accepted_at)

    po_results = []
    due_order_count = 0
    on_time_in_full_due_count = 0
    closed_order_count = 0
    for po_number, order in order_map.items():
        metric = metrics[po_number]
        due = metric["due"]
        line_results = []
        fully_received = bool(metric["lines"])
        for line_id, line in metric["lines"].items():
            ordered = line["ordered"]
            shipped = line["shipped"]
            accepted = line["accepted"]
            if shipped - ordered > quantity_tolerance:
                add("quantity_overage", f"Total shipped quantity exceeds ordered quantity for PO {po_number}, line {line_id}.", ["purchase_orders", "shipments"], shipped, ordered)
            if accepted - shipped > quantity_tolerance:
                add("receipt_overage", f"Accepted quantity exceeds shipped quantity for PO {po_number}, line {line_id}.", ["purchase_orders", "shipments", "receipts"], accepted, shipped)
            if accepted + quantity_tolerance < ordered:
                fully_received = False
            line_results.append({
                "po_line_id": line_id,
                "sku": line["sku"],
                "unit": line["unit"],
                "ordered_quantity": str(ordered),
                "shipped_quantity": str(shipped),
                "accepted_quantity": str(accepted),
                "open_quantity": str(max(ordered - accepted, Decimal("0"))),
            })
        accepted_times = metric["accepted_times"]
        final_acceptance = max(accepted_times) if accepted_times else None
        is_due = due <= as_of
        on_time_in_full = None
        if fully_received:
            closed_order_count += 1
            on_time_in_full = bool(final_acceptance and final_acceptance <= due + grace)
        if is_due:
            due_order_count += 1
            if fully_received and on_time_in_full:
                on_time_in_full_due_count += 1

        if fully_received:
            state = "CLOSED ON TIME" if on_time_in_full else "CLOSED LATE / VERIFY ACCEPTANCE"
        elif is_due and as_of > due + grace:
            state = "OVERDUE"
            add("po_overdue", f"PO {po_number} remains short of accepted quantity after its delivery commitment.", ["purchase_orders", "receipts"], as_of.isoformat(), due.isoformat())
        elif metric["shipment_states"] and all(value.startswith(("DELIVERED", "DELIVERY CONFIRMED")) for value in metric["shipment_states"]):
            if metric["accepted_times"]:
                state = "DELIVERED / ACCEPTANCE PARTIAL"
            else:
                state = "DELIVERED / RECEIPT PENDING"
        elif "AT RISK" in metric["shipment_states"] or "ETA PASSED / DELIVERY UNCONFIRMED" in metric["shipment_states"]:
            state = "AT RISK"
        elif metric["shipment_ids"]:
            state = "IN TRANSIT / PARTIAL"
        else:
            state = "AWAITING SHIPMENT"
            if is_due:
                add("shipment_missing", f"PO {po_number} has no shipment record and its delivery commitment has passed.", ["purchase_orders", "shipments"], as_of.isoformat(), due.isoformat())

        po_results.append({
            "po_number": po_number,
            "supplier_id": order.get("supplier_id"),
            "status": state,
            "requested_delivery_at": due.isoformat(),
            "shipment_count": len(metric["shipment_ids"]),
            "receipt_count": len(metric["receipt_ids"]),
            "accepted_at": final_acceptance.isoformat() if final_acceptance else None,
            "on_time_in_full": on_time_in_full if is_due else None,
            "lines": line_results,
        })

    otif_percent = round((on_time_in_full_due_count / due_order_count) * 100, 2) if due_order_count else None
    return {
        "as_of": as_of.isoformat(),
        "summary": {
            "purchase_order_count": len(order_map),
            "shipment_count": len(shipment_results),
            "exception_count": len(exceptions),
            "closed_order_count": closed_order_count,
            "eligible_due_order_count": due_order_count,
            "on_time_in_full_due_order_count": on_time_in_full_due_count,
            "otif_percent_of_due_orders": otif_percent,
            "otif_note": "All supplied POs due by the report as-of time are in the denominator, including overdue/open orders. Future-due POs are excluded. This is a descriptive measure of the supplied dataset, not a supplier certification or forecast.",
        },
        "purchase_orders": po_results,
        "shipments": shipment_results,
        "exceptions": exceptions,
        "limitations": [
            "This is file-based reconciliation; no live carrier tracking, predictive ETA, geolocation or external system is queried.",
            "A carrier DELIVERED milestone is not proof of buyer acceptance; accepted receipt records are tracked separately.",
            "OTIF uses every supplied PO due by as_of in the denominator; missing or biased history makes the result unrepresentative.",
            "No supplier email, PO change, reroute, carrier booking, payment or ERP write is performed.",
        ],
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        result = analyze(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0

if __name__ == "__main__":
    sys.exit(main())
