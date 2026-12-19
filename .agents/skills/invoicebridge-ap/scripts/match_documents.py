#!/usr/bin/env python3
"""Deterministic AP document checks for normalized JSON. No network or ERP writes."""
from __future__ import annotations
import argparse
import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

SEVERITY = {
    "supplier_mismatch": "HIGH", "currency_mismatch": "HIGH",
    "quantity_overage": "HIGH", "payment_overage": "HIGH",
    "receipt_missing": "HIGH", "po_missing": "HIGH",
    "supplier_missing": "HIGH", "currency_missing": "HIGH",
    "line_mapping": "MEDIUM", "price_variance": "MEDIUM",
    "amount_arithmetic": "MEDIUM", "tax_review": "MEDIUM",
    "duplicate_suspected": "MEDIUM", "payment_identity_missing": "MEDIUM",
    "payment_supplier_mismatch": "MEDIUM", "po_mismatch": "HIGH",
    "duplicate_receipt": "HIGH", "duplicate_payment_reference": "HIGH", "payment_amount_invalid": "MEDIUM", "receipt_reference": "HIGH",
}

def decimal_value(value, field):
    try:
        result = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        raise ValueError(f"{field} must be numeric, got {value!r}")
    if not result.is_finite():
        raise ValueError(f"{field} must be a finite number")
    return result

def money(value, places):
    quantum = Decimal("1").scaleb(-places)
    return value.quantize(quantum, rounding=ROUND_HALF_UP)

def normalize_invoice(value):
    return "".join(str(value or "").upper().split())

def match_bundle(data):
    if not isinstance(data, dict):
        raise ValueError("input root must be a JSON object")
    invoice = data.get("invoice") or {}
    po = data.get("purchase_order") or None
    if not isinstance(invoice, dict):
        raise ValueError("invoice must be an object")
    if po is not None and not isinstance(po, dict):
        raise ValueError("purchase_order must be an object or null")
    policy = data.get("policy") or {}
    places = int(policy.get("currency_minor_units", 2))
    if not 0 <= places <= 6:
        raise ValueError("currency_minor_units must be between 0 and 6")
    qty_tolerance = decimal_value(policy.get("quantity_tolerance", 0), "quantity_tolerance")
    price_tolerance = decimal_value(policy.get("unit_price_tolerance", 0), "unit_price_tolerance")
    amount_tolerance = decimal_value(policy.get("amount_tolerance", 0), "amount_tolerance")
    if min(qty_tolerance, price_tolerance, amount_tolerance) < 0:
        raise ValueError("tolerances must be non-negative")

    exceptions, line_checks = [], []

    def add(category, message, refs=None, observed=None, expected=None):
        exceptions.append({
            "id": f"EX-{len(exceptions)+1:03d}",
            "category": category,
            "severity": SEVERITY.get(category, "LOW"),
            "message": message,
            "source_refs": refs or [],
            "observed": str(observed) if observed is not None else None,
            "expected": str(expected) if expected is not None else None,
        })

    if not invoice:
        raise ValueError("invoice object is required")
    if not invoice.get("invoice_number"):
        add("line_mapping", "Invoice number is missing.", ["invoice"])

    supplier_id = invoice.get("supplier_id")
    currency = invoice.get("currency")
    invoice_po_number = invoice.get("purchase_order_number")
    po_number_match = supplier_match = currency_match = False
    if po is None:
        add("po_missing", "Purchase order was not supplied; three-way match cannot complete.", ["invoice"])
    else:
        if not invoice_po_number or not po.get("po_number"):
            add("po_missing", "Invoice or PO is missing its stable PO number; exact linkage cannot be verified.", ["invoice", "purchase_order"])
        elif invoice_po_number != po.get("po_number"):
            add("po_mismatch", "Invoice PO number does not exactly match the supplied purchase order; PO comparisons are disabled.", ["invoice", "purchase_order"], invoice_po_number, po.get("po_number"))
        else:
            po_number_match = True
        if not supplier_id or not po.get("supplier_id"):
            add("supplier_missing", "Stable supplier ID is missing from invoice or PO; display-name similarity is not identity proof.", ["invoice", "purchase_order"])
        elif supplier_id != po.get("supplier_id"):
            add("supplier_mismatch", "Invoice supplier ID does not exactly match PO supplier ID; PO comparisons are disabled.", ["invoice", "purchase_order"], supplier_id, po.get("supplier_id"))
        else:
            supplier_match = True
        if not currency or not po.get("currency"):
            add("currency_missing", "Currency code is missing from invoice or PO.", ["invoice", "purchase_order"])
        elif currency != po.get("currency"):
            add("currency_mismatch", "Invoice and PO currencies differ; PO price comparisons are disabled.", ["invoice", "purchase_order"], currency, po.get("currency"))
        else:
            currency_match = True

    po_identity_valid = po is not None and po_number_match and supplier_match
    po_price_comparison_valid = po_identity_valid and currency_match

    header_fields = ("subtotal", "tax", "freight", "discount", "total")
    header_complete = all(field in invoice for field in header_fields)
    total = None
    if header_complete:
        subtotal = decimal_value(invoice["subtotal"], "subtotal")
        tax = decimal_value(invoice["tax"], "tax")
        freight = decimal_value(invoice["freight"], "freight")
        discount = decimal_value(invoice["discount"], "discount")
        total = money(decimal_value(invoice["total"], "total"), places)
        calculated_total = money(subtotal + tax + freight - discount, places)
        if abs(calculated_total - total) > amount_tolerance:
            add("amount_arithmetic", "Invoice total does not equal subtotal + tax + freight - discount.", ["invoice"], total, calculated_total)
    else:
        add("amount_arithmetic", "Invoice header is missing subtotal, tax, freight, discount, or total; arithmetic could not be fully checked.", ["invoice"])

    invoice_lines = invoice.get("lines") or []
    if not invoice_lines:
        add("line_mapping", "Invoice contains no line items; line-level reconciliation is unavailable.", ["invoice"])

    po_lines = {}
    if po_identity_valid:
        raw_po_lines = po.get("lines") or []
        if not isinstance(raw_po_lines, list) or not all(isinstance(row, dict) for row in raw_po_lines):
            raise ValueError("purchase_order.lines must be an array of objects")
        po_line_counts = {}
        for item in raw_po_lines:
            key = str(item.get("po_line_id") or "")
            if key:
                po_line_counts[key] = po_line_counts.get(key, 0) + 1
        duplicate_po_lines = {key for key, count in po_line_counts.items() if count > 1}
        for item in raw_po_lines:
            key = str(item.get("po_line_id") or "")
            if key and key not in duplicate_po_lines:
                po_lines[key] = item
        if duplicate_po_lines:
            add("line_mapping", "Purchase order contains duplicate line IDs; ambiguous lines were excluded.", ["purchase_order"], sorted(duplicate_po_lines))

    raw_receipts = data.get("receipts") or []
    if not isinstance(raw_receipts, list) or not all(isinstance(row, dict) for row in raw_receipts):
        raise ValueError("receipts must be an array of objects")
    receipt_id_counts = {}
    for row in raw_receipts:
        key = str(row.get("receipt_id") or "")
        if key:
            receipt_id_counts[key] = receipt_id_counts.get(key, 0) + 1
    duplicate_receipt_ids = {key for key, count in receipt_id_counts.items() if count > 1}
    receipt_totals = {}
    accepted_receipt_ids = []
    for receipt in raw_receipts:
        receipt_id = str(receipt.get("receipt_id") or "")
        if not receipt_id:
            add("receipt_reference", "Receipt without a stable receipt ID was excluded.", ["receipts"])
            continue
        if receipt_id in duplicate_receipt_ids:
            if not any(x["category"] == "duplicate_receipt" and x["observed"] == receipt_id for x in exceptions):
                add("duplicate_receipt", "Duplicate receipt ID detected; all copies were excluded.", ["receipts"], receipt_id)
            continue
        if not po_identity_valid:
            continue
        if receipt.get("po_number") != invoice_po_number or receipt.get("supplier_id") != supplier_id:
            add("receipt_reference", "Receipt PO or supplier identity does not match the invoice and PO; accepted quantity was excluded.", ["receipts", "invoice", "purchase_order"], receipt.get("po_number"), invoice_po_number)
            continue
        receipt_lines = receipt.get("lines") or []
        if not isinstance(receipt_lines, list) or not all(isinstance(row, dict) for row in receipt_lines):
            raise ValueError(f"{receipt_id}.lines must be an array of objects")
        receipt_has_valid_quantity = False
        for line in receipt_lines:
            key = str(line.get("po_line_id") or "")
            po_line = po_lines.get(key)
            if po_line is None or not line.get("unit") or line.get("unit") != po_line.get("unit"):
                add("line_mapping", "Receipt line has an unknown PO line or unit mismatch; accepted quantity was excluded.", ["receipts", "purchase_order"], key)
                continue
            accepted = decimal_value(line.get("accepted_quantity"), "accepted_quantity")
            if accepted < 0:
                raise ValueError("accepted_quantity cannot be negative")
            receipt_totals[key] = receipt_totals.get(key, Decimal("0")) + accepted
            receipt_has_valid_quantity = receipt_has_valid_quantity or accepted > 0
        if receipt_has_valid_quantity:
            accepted_receipt_ids.append(receipt_id)

    seen_po_lines = set()
    calculated_net_lines = []
    supplied_tax_lines = []
    tax_lines_complete = True

    for index, inv_line in enumerate(invoice_lines, start=1):
        if not isinstance(inv_line, dict):
            add("line_mapping", f"Invoice line {index} is not an object.", ["invoice"])
            line_checks.append({"invoice_line_id": None, "status": "MISSING EVIDENCE", "checks": ["Invalid line object."]})
            continue
        line_id = str(inv_line.get("po_line_id", ""))
        state = {"invoice_line_id": line_id or None, "status": "MATCH", "checks": []}

        def mark(status, message):
            priority = {"MATCH": 0, "MANUAL REVIEW": 1, "MISSING EVIDENCE": 2, "VARIANCE": 3}
            if priority.get(status, 0) > priority.get(state["status"], 0):
                state["status"] = status
            state["checks"].append(message)

        po_line = po_lines.get(line_id)
        if not line_id or po_line is None:
            mark("MISSING EVIDENCE", "No exact PO line mapping.")
            add("line_mapping", f"Invoice line {index} has no exact PO line reference or matching PO line.", ["invoice", "purchase_order"], line_id or None)
            line_checks.append(state)
            continue
        if line_id in seen_po_lines:
            mark("MANUAL REVIEW", "Repeated invoice reference to the same PO line; split-billing policy must be checked.")
            add("line_mapping", f"Multiple invoice lines map to PO line {line_id}; verify approved split-billing policy.", ["invoice", "purchase_order"], line_id, "unique mapping or approved split")
        seen_po_lines.add(line_id)

        for field in ("sku", "unit"):
            if inv_line.get(field) is None or po_line.get(field) is None:
                mark("MISSING EVIDENCE", f"{field} is missing on invoice or PO line.")
                add("line_mapping", f"{field} evidence is missing for PO line {line_id}.", ["invoice", "purchase_order"])
            elif inv_line.get(field) != po_line.get(field):
                mark("VARIANCE", f"{field} differs from PO.")
                add("line_mapping", f"{field} differs for PO line {line_id}.", ["invoice", "purchase_order"], inv_line.get(field), po_line.get(field))

        quantity = None
        if "quantity" not in inv_line or "ordered_quantity" not in po_line:
            mark("MISSING EVIDENCE", "Invoice or PO quantity is missing.")
            add("line_mapping", f"Quantity evidence is missing for PO line {line_id}.", ["invoice", "purchase_order"])
        else:
            quantity = decimal_value(inv_line["quantity"], "invoice quantity")
            ordered = decimal_value(po_line["ordered_quantity"], "ordered_quantity")
            if quantity < 0 or ordered < 0:
                raise ValueError("invoice and ordered quantities cannot be negative")
            if quantity - ordered > qty_tolerance:
                mark("VARIANCE", "Invoiced quantity exceeds ordered quantity.")
                add("quantity_overage", f"Invoice quantity exceeds ordered quantity for PO line {line_id}.", ["invoice", "purchase_order"], quantity, ordered)

        net_calculated = None
        if quantity is None or "unit_price" not in inv_line:
            mark("MISSING EVIDENCE", "Invoice quantity or unit price is missing; line arithmetic is incomplete.")
        else:
            price = decimal_value(inv_line["unit_price"], "invoice unit_price")
            if po_price_comparison_valid:
                po_price = decimal_value(po_line["unit_price"], "PO unit_price") if po_line.get("unit_price") is not None else None
                if po_price is None:
                    mark("MISSING EVIDENCE", "PO unit price is missing.")
                    add("line_mapping", f"PO unit price is missing for line {line_id}.", ["purchase_order"])
                elif abs(price - po_price) > price_tolerance:
                    mark("VARIANCE", "Invoice unit price differs from PO.")
                    add("price_variance", f"Unit price differs for PO line {line_id}.", ["invoice", "purchase_order"], price, po_price)
            elif po_line is not None:
                mark("MANUAL REVIEW", "PO identity or currency is not verified; PO unit-price comparison was not performed.")
            net_calculated = money(quantity * price, places)
            calculated_net_lines.append(net_calculated)
            if "line_net_amount" in inv_line:
                supplied_net = money(decimal_value(inv_line["line_net_amount"], "line_net_amount"), places)
                if abs(supplied_net - net_calculated) > amount_tolerance:
                    mark("VARIANCE", "Line net amount does not equal quantity × unit price.")
                    add("amount_arithmetic", f"Line net amount mismatch for PO line {line_id}.", ["invoice"], supplied_net, net_calculated)

        if line_id not in receipt_totals:
            mark("MISSING EVIDENCE", "Accepted receipt quantity was not supplied.")
            add("receipt_missing", f"No accepted receipt evidence for PO line {line_id}.", ["invoice", "purchase_order", "receipts"])
        elif quantity is not None and quantity - receipt_totals[line_id] > qty_tolerance:
            mark("VARIANCE", "Invoiced quantity exceeds accepted receipt quantity.")
            add("quantity_overage", f"Invoice quantity exceeds accepted receipt quantity for PO line {line_id}.", ["invoice", "receipts"], quantity, receipt_totals[line_id])

        if po_identity_valid and inv_line.get("tax_rate") != po_line.get("tax_rate"):
            mark("MANUAL REVIEW", "Tax rate differs or is not evidenced; finance/tax review required.")
            add("tax_review", f"Tax rate differs or is missing for PO line {line_id}; no legal tax conclusion is made.", ["invoice", "purchase_order"], inv_line.get("tax_rate"), po_line.get("tax_rate"))

        line_tax = None
        if "line_tax_amount" in inv_line:
            line_tax = money(decimal_value(inv_line["line_tax_amount"], "line_tax_amount"), places)
            supplied_tax_lines.append(line_tax)
        else:
            tax_lines_complete = False
        if "line_gross_amount" in inv_line:
            if net_calculated is None or line_tax is None:
                mark("MISSING EVIDENCE", "Gross amount supplied but net/tax components are incomplete.")
            else:
                gross = money(decimal_value(inv_line["line_gross_amount"], "line_gross_amount"), places)
                if abs(gross - net_calculated - line_tax) > amount_tolerance:
                    mark("VARIANCE", "Line gross amount does not equal line net amount plus line tax amount.")
                    add("amount_arithmetic", f"Gross amount arithmetic mismatch for PO line {line_id}.", ["invoice"], gross, net_calculated + line_tax)
        elif line_tax is not None:
            tax_lines_complete = False
        line_checks.append(state)

    if header_complete and invoice_lines and len(calculated_net_lines) == len(invoice_lines):
        lines_net_total = money(sum(calculated_net_lines, Decimal("0")), places)
        invoice_subtotal = money(decimal_value(invoice["subtotal"], "subtotal"), places)
        if abs(lines_net_total - invoice_subtotal) > amount_tolerance:
            add("amount_arithmetic", "Sum of calculated line net amounts differs from invoice subtotal.", ["invoice"], lines_net_total, invoice_subtotal)
    if header_complete and tax_lines_complete and invoice_lines and len(supplied_tax_lines) == len(invoice_lines):
        tax_sum = money(sum(supplied_tax_lines, Decimal("0")), places)
        header_tax = money(decimal_value(invoice["tax"], "tax"), places)
        if abs(tax_sum - header_tax) > amount_tolerance:
            add("amount_arithmetic", "Sum of line tax amounts differs from invoice header tax.", ["invoice"], tax_sum, header_tax)

    for prior in data.get("prior_invoices") or []:
        if (prior.get("supplier_id") == supplier_id and supplier_id and
            normalize_invoice(prior.get("invoice_number")) == normalize_invoice(invoice.get("invoice_number")) and
            prior.get("invoice_number")):
            add("duplicate_suspected", "Supplier ID and normalized invoice number match a prior record; verify manually.", ["invoice", "prior_invoices"], invoice.get("invoice_number"), prior.get("invoice_number"))

    candidate_payments = [
        row for row in (data.get("payments") or [])
        if isinstance(row, dict) and normalize_invoice(row.get("invoice_number")) == normalize_invoice(invoice.get("invoice_number"))
    ]
    payment_identity_missing = [row for row in candidate_payments if not row.get("supplier_id")]
    for row in payment_identity_missing:
        add("payment_identity_missing", "A payment record has no supplier ID and was excluded from the settled total.", ["payments", "invoice"], row.get("reference"))
    supplier_mismatch_rows = [row for row in candidate_payments if supplier_id and row.get("supplier_id") and row.get("supplier_id") != supplier_id]
    for row in supplier_mismatch_rows:
        add("payment_supplier_mismatch", "A payment record with this invoice number belongs to a different supplier and was excluded.", ["payments", "invoice"], row.get("supplier_id"), supplier_id)
    matching_supplier_rows = [row for row in candidate_payments if supplier_id and row.get("supplier_id") == supplier_id]
    ref_counts = {}
    for row in data.get("payments") or []:
        reference = str(row.get("reference") or "")
        if reference:
            ref_counts[reference] = ref_counts.get(reference, 0) + 1
    duplicate_refs = {ref for ref, count in ref_counts.items() if count > 1}
    pay_rows, duplicate_payment_count, missing_reference_count = [], 0, 0
    for row in matching_supplier_rows:
        reference = str(row.get("reference") or "")
        if not reference:
            missing_reference_count += 1
            add("payment_identity_missing", "Payment row has no stable reference and was excluded to prevent duplicate counting.", ["payments", "invoice"])
            continue
        if reference in duplicate_refs:
            duplicate_payment_count += 1
            if not any(x["category"] == "duplicate_payment_reference" and x["observed"] == reference for x in exceptions):
                add("duplicate_payment_reference", "Duplicate payment reference detected; all copies were excluded.", ["payments"], reference)
            continue
        pay_rows.append(row)
    settled = [row for row in pay_rows if str(row.get("status", "")).upper() in {"SETTLED", "CLEARED"}]
    non_settled = [row for row in pay_rows if row not in settled]
    paid = Decimal("0")
    cross_currency = []
    for row in settled:
        if not row.get("currency"):
            add("currency_missing", "A settled payment has no currency and was excluded from the total.", ["payments", "invoice"])
        elif row.get("currency") != currency:
            cross_currency.append(row)
        else:
            amount = decimal_value(row.get("amount"), "payment amount")
            if amount <= 0:
                add("payment_amount_invalid", "Non-positive settled payment amount was excluded pending refund/reversal review.", ["payments", "invoice"], amount, "> 0")
                continue
            paid += amount
    if cross_currency:
        add("currency_mismatch", "Settled payment record uses a different currency and was excluded from the total.", ["payments", "invoice"])
    paid = money(paid, places)
    if total is None:
        payment_status = "MISSING EVIDENCE"
    elif paid == 0:
        payment_status = "UNPAID" if pay_rows else "MISSING EVIDENCE"
    elif paid < total:
        payment_status = "PARTIALLY PAID"
    elif paid > total:
        payment_status = "OVERPAID"
        add("payment_overage", "Settled payments exceed invoice total; stop and reconcile before further payment.", ["payments", "invoice"], paid, total)
    else:
        payment_status = "PAID"
    outstanding = max(total - paid, Decimal("0")) if total is not None else None
    overpaid = max(paid - total, Decimal("0")) if total is not None else None

    overall = "INSUFFICIENT EVIDENCE" if po is None else (
        "EXCEPTIONS FOUND" if exceptions or any(row["status"] != "MATCH" for row in line_checks) else "MATCHED"
    )
    supplier_status = "MISSING EVIDENCE" if not po or not supplier_id or not po.get("supplier_id") else ("MATCH" if supplier_id == po.get("supplier_id") else "VARIANCE")
    currency_status = "MISSING EVIDENCE" if not po or not currency or not po.get("currency") else ("MATCH" if currency == po.get("currency") else "VARIANCE")
    po_number_status = "MISSING EVIDENCE" if not po or not invoice_po_number or not po.get("po_number") else ("MATCH" if invoice_po_number == po.get("po_number") else "VARIANCE")
    return {
        "overall_status": overall,
        "invoice_number": invoice.get("invoice_number"),
        "purchase_order_number": invoice_po_number,
        "currency": currency,
        "header_checks": {"purchase_order_number": po_number_status, "supplier_id": supplier_status, "currency": currency_status},
        "line_checks": line_checks,
        "receipt_summary": {
            "accepted_receipt_count": len(accepted_receipt_ids),
            "excluded_duplicate_receipt_ids": len(duplicate_receipt_ids),
        },
        "payment_summary": {
            "status": payment_status,
            "settled_amount": str(paid),
            "outstanding_amount": str(outstanding) if outstanding is not None else None,
            "overpayment_amount": str(overpaid) if overpaid is not None else None,
            "currency": currency,
            "non_settled_records": len(non_settled),
            "excluded_unknown_supplier_records": len(payment_identity_missing),
            "excluded_different_supplier_records": len(supplier_mismatch_rows),
            "excluded_duplicate_reference_records": duplicate_payment_count,
            "excluded_missing_reference_records": missing_reference_count,
        },
        "exceptions": exceptions,
        "limitations": [
            "Document authenticity is not established.",
            "Tax treatment requires qualified finance/tax review.",
            "Payments are counted only when supplier ID, normalized invoice number, currency and a unique payment reference match.",
            "No payment, ERP posting, supplier-master change, bank action, or external network operation is performed.",
        ],
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        result = match_bundle(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, json.JSONDecodeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    output = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(output + "\n", encoding="utf-8")
    else:
        print(output)
    return 0

if __name__ == "__main__":
    sys.exit(main())
