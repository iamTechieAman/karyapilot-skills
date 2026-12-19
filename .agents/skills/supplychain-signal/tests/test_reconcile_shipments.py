import copy
import importlib.util
import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("supply_signal", HERE / "scripts" / "reconcile_shipments.py")
signal = importlib.util.module_from_spec(spec)
spec.loader.exec_module(signal)
SAMPLE = json.loads((HERE / "assets" / "sample-input.json").read_text())

class SupplyChainSignalTests(unittest.TestCase):
    def data(self):
        return copy.deepcopy(SAMPLE)

    def complete_receipt(self, data, accepted_at="2026-12-20T14:00:00+05:30"):
        data["receipts"] = [{
            "receipt_id": "GRN-SYN-01",
            "po_number": "PO-SYN-1001",
            "supplier_id": "SUP-SYN-01",
            "shipment_id": "SHP-SYN-01",
            "accepted_at": accepted_at,
            "lines": [
                {"po_line_id": "10", "accepted_quantity": 10, "unit": "EA"},
                {"po_line_id": "20", "accepted_quantity": 5, "unit": "BOX"}
            ]
        }]
        return data

    def test_sample_shipment_is_in_transit(self):
        result = signal.analyze(SAMPLE)
        self.assertEqual(result["shipments"][0]["status"], "IN TRANSIT")
        self.assertEqual(result["purchase_orders"][0]["status"], "IN TRANSIT / PARTIAL")

    def test_as_of_must_have_timezone(self):
        data = self.data()
        data["as_of"] = "2026-12-19T12:00:00"
        with self.assertRaises(ValueError):
            signal.analyze(data)

    def test_eta_after_promise_is_at_risk(self):
        data = self.data()
        data["shipments"][0]["estimated_arrival_at"] = "2026-12-22T12:00:00+05:30"
        result = signal.analyze(data)
        self.assertEqual(result["shipments"][0]["status"], "AT RISK")
        self.assertTrue(any(row["category"] == "eta_at_risk" for row in result["exceptions"]))

    def test_old_milestone_is_stale(self):
        data = self.data()
        data["as_of"] = "2026-12-22T12:00:00+05:30"
        result = signal.analyze(data)
        self.assertTrue(any(row["category"] == "stale_milestone" for row in result["exceptions"]))

    def test_supplier_mismatch_is_flagged(self):
        data = self.data()
        data["shipments"][0]["supplier_id"] = "SUP-OTHER"
        result = signal.analyze(data)
        self.assertTrue(any(row["category"] == "supplier_mismatch" for row in result["exceptions"]))

    def test_missing_required_document_is_flagged(self):
        data = self.data()
        data["shipments"][0]["documents"] = [{"type": "ASN", "status": "PRESENT"}]
        result = signal.analyze(data)
        self.assertTrue(any(row["category"] == "missing_document" for row in result["exceptions"]))

    def test_duplicate_shipment_id_is_flagged(self):
        data = self.data()
        data["shipments"].append(copy.deepcopy(data["shipments"][0]))
        result = signal.analyze(data)
        self.assertTrue(any(row["category"] == "duplicate_shipment" for row in result["exceptions"]))

    def test_shipped_quantity_over_order_is_flagged(self):
        data = self.data()
        data["shipments"][0]["lines"][0]["quantity"] = 11
        result = signal.analyze(data)
        self.assertTrue(any(row["category"] == "quantity_overage" for row in result["exceptions"]))

    def test_receipt_quantity_over_shipped_is_flagged(self):
        data = self.data()
        data["as_of"] = "2026-12-21T12:00:00+05:30"
        data["receipts"] = [{
            "receipt_id": "GRN-SYN-01", "po_number": "PO-SYN-1001",
            "supplier_id": "SUP-SYN-01", "shipment_id": "SHP-SYN-01", "accepted_at": "2026-12-20T12:00:00+05:30",
            "lines": [{"po_line_id": "10", "accepted_quantity": 12, "unit": "EA"}]
        }]
        result = signal.analyze(data)
        self.assertTrue(any(row["category"] == "receipt_overage" for row in result["exceptions"]))

    def test_due_po_is_counted_in_otif_only_when_accepted_in_time(self):
        data = self.complete_receipt(self.data())
        data["as_of"] = "2026-12-21T12:00:00+05:30"
        result = signal.analyze(data)
        summary = result["summary"]
        self.assertEqual(summary["eligible_due_order_count"], 1)
        self.assertEqual(summary["on_time_in_full_due_order_count"], 1)
        self.assertEqual(summary["otif_percent_of_due_orders"], 100.0)
        self.assertEqual(result["shipments"][0]["status"], "DELIVERY CONFIRMED BY BUYER RECEIPT")
        self.assertIsNotNone(result["shipments"][0]["buyer_accepted_at"])

    def test_overdue_open_po_stays_in_otif_denominator(self):
        data = self.data()
        data["as_of"] = "2026-12-22T12:00:00+05:30"
        result = signal.analyze(data)
        summary = result["summary"]
        self.assertEqual(summary["eligible_due_order_count"], 1)
        self.assertEqual(summary["on_time_in_full_due_order_count"], 0)
        self.assertEqual(summary["otif_percent_of_due_orders"], 0.0)
        self.assertEqual(result["purchase_orders"][0]["status"], "OVERDUE")

    def test_late_accepted_po_is_closed_but_not_otif(self):
        data = self.complete_receipt(self.data(), "2026-12-21T10:00:00+05:30")
        data["as_of"] = "2026-12-22T12:00:00+05:30"
        result = signal.analyze(data)
        self.assertEqual(result["purchase_orders"][0]["status"], "CLOSED LATE / VERIFY ACCEPTANCE")
        self.assertEqual(result["summary"]["eligible_due_order_count"], 1)
        self.assertEqual(result["summary"]["on_time_in_full_due_order_count"], 0)
        self.assertEqual(result["summary"]["otif_percent_of_due_orders"], 0.0)

    def test_future_due_po_is_excluded_from_otif_denominator(self):
        result = signal.analyze(SAMPLE)
        self.assertEqual(result["summary"]["eligible_due_order_count"], 0)
        self.assertIsNone(result["summary"]["otif_percent_of_due_orders"])

    def test_delivered_milestone_without_receipt_does_not_close_po(self):
        data = self.data()
        data["as_of"] = "2026-12-22T12:00:00+05:30"
        data["shipments"][0]["milestones"].append({
            "event_id": "EV-SYN-02", "code": "DELIVERED",
            "occurred_at": "2026-12-20T14:00:00+05:30", "source": "Synthetic carrier event"
        })
        result = signal.analyze(data)
        self.assertEqual(result["shipments"][0]["status"], "DELIVERED ON TIME")
        self.assertEqual(result["purchase_orders"][0]["status"], "OVERDUE")
        self.assertEqual(result["summary"]["closed_order_count"], 0)

    def test_carrier_delivery_with_partial_grn_before_due_is_not_closed(self):
        data = self.data()
        data["as_of"] = "2026-12-20T12:00:00+05:30"
        data["shipments"][0]["milestones"].append({
            "event_id": "EV-SYN-02", "code": "DELIVERED",
            "occurred_at": "2026-12-20T09:00:00+05:30", "source": "Synthetic carrier event"
        })
        data["receipts"] = [{
            "receipt_id": "GRN-SYN-PARTIAL", "po_number": "PO-SYN-1001",
            "supplier_id": "SUP-SYN-01", "shipment_id": "SHP-SYN-01", "accepted_at": "2026-12-20T10:00:00+05:30",
            "lines": [{"po_line_id": "10", "accepted_quantity": 10, "unit": "EA"}]
        }]
        result = signal.analyze(data)
        self.assertEqual(result["shipments"][0]["status"], "DELIVERED ON TIME")
        self.assertEqual(result["purchase_orders"][0]["status"], "DELIVERED / ACCEPTANCE PARTIAL")
        self.assertEqual(result["summary"]["eligible_due_order_count"], 0)
        self.assertEqual(result["summary"]["on_time_in_full_due_order_count"], 0)
        self.assertIsNone(result["summary"]["otif_percent_of_due_orders"])

    def test_duplicate_event_id_is_flagged(self):
        data = self.data()
        data["shipments"][0]["milestones"].append(copy.deepcopy(data["shipments"][0]["milestones"][0]))
        result = signal.analyze(data)
        self.assertTrue(any(row["category"] == "duplicate_event" for row in result["exceptions"]))

    def test_unknown_po_reference_is_flagged(self):
        data = self.data()
        data["shipments"][0]["po_number"] = "PO-UNKNOWN"
        result = signal.analyze(data)
        self.assertTrue(any(row["category"] == "unknown_po" for row in result["exceptions"]))

    def test_negative_quantity_rejected(self):
        data = self.data()
        data["shipments"][0]["lines"][0]["quantity"] = -1
        with self.assertRaises(ValueError):
            signal.analyze(data)

    def test_receipt_link_to_unknown_shipment_is_flagged(self):
        data = self.data()
        data["receipts"] = [{
            "receipt_id": "GRN-SYN-02", "po_number": "PO-SYN-1001",
            "supplier_id": "SUP-SYN-01", "shipment_id": "SHP-UNKNOWN", "accepted_at": "2026-12-20T12:00:00+05:30",
            "lines": [{"po_line_id": "10", "accepted_quantity": 10, "unit": "EA"}]
        }]
        result = signal.analyze(data)
        self.assertTrue(any(row["category"] == "receipt_reference" for row in result["exceptions"]))

    def test_future_milestone_after_as_of_is_excluded(self):
        data = self.data()
        data["shipments"][0]["milestones"].append({
            "event_id": "EV-FUTURE", "code": "DELIVERED",
            "occurred_at": "2026-12-20T16:00:00+05:30", "source": "Synthetic future event"
        })
        result = signal.analyze(data)
        self.assertIsNone(result["shipments"][0]["actual_delivery_at"])
        self.assertTrue(any(row["category"] == "future_event" for row in result["exceptions"]))


    def test_wrong_shipment_grn_is_excluded_from_accepted_quantity(self):
        data = self.data()
        data["as_of"] = "2026-12-21T12:00:00+05:30"
        data["receipts"] = [{
            "receipt_id": "GRN-WRONG", "po_number": "PO-SYN-1001",
            "supplier_id": "SUP-SYN-01", "shipment_id": "SHP-WRONG",
            "accepted_at": "2026-12-20T12:00:00+05:30",
            "lines": [{"po_line_id": "10", "accepted_quantity": 10, "unit": "EA"}]
        }]
        result = signal.analyze(data)
        self.assertEqual(result["purchase_orders"][0]["lines"][0]["accepted_quantity"], "0")

    def test_wrong_supplier_grn_is_excluded(self):
        data = self.data()
        data["receipts"] = [{
            "receipt_id": "GRN-WRONG", "po_number": "PO-SYN-1001",
            "supplier_id": "SUP-OTHER", "shipment_id": "SHP-SYN-01",
            "accepted_at": "2026-12-20T12:00:00+05:30",
            "lines": [{"po_line_id": "10", "accepted_quantity": 10, "unit": "EA"}]
        }]
        result = signal.analyze(data)
        self.assertEqual(result["purchase_orders"][0]["lines"][0]["accepted_quantity"], "0")

    def test_duplicate_receipt_id_excludes_all_copies(self):
        data = self.complete_receipt(self.data())
        data["receipts"].append(copy.deepcopy(data["receipts"][0]))
        result = signal.analyze(data)
        self.assertEqual(result["purchase_orders"][0]["lines"][0]["accepted_quantity"], "0")
        self.assertTrue(any(x["category"] == "duplicate_receipt" for x in result["exceptions"]))

    def test_duplicate_po_makes_otif_unavailable(self):
        data = self.data()
        data["purchase_orders"].append(copy.deepcopy(data["purchase_orders"][0]))
        result = signal.analyze(data)
        self.assertIsNone(result["summary"]["otif_percent_of_due_orders"])
        self.assertEqual(result["summary"]["otif_calculation_status"], "INCOMPLETE INPUT")

    def test_same_event_id_in_different_shipments_not_global_duplicate(self):
        data = self.data()
        second = copy.deepcopy(data["shipments"][0])
        second["shipment_id"] = "SHP-SYN-02"
        data["shipments"].append(second)
        result = signal.analyze(data)
        self.assertFalse(any(x["category"] == "duplicate_event" for x in result["exceptions"]))


    def test_duplicate_po_line_ids_make_otif_unavailable(self):
        data = self.data()
        data["purchase_orders"][0]["lines"].append(copy.deepcopy(data["purchase_orders"][0]["lines"][0]))
        result = signal.analyze(data)
        self.assertIsNone(result["summary"]["otif_percent_of_due_orders"])
        self.assertEqual(result["summary"]["otif_calculation_status"], "INCOMPLETE INPUT")

    def test_missing_po_line_id_makes_otif_unavailable(self):
        data = self.data()
        data["purchase_orders"][0]["lines"][0].pop("po_line_id")
        result = signal.analyze(data)
        self.assertIsNone(result["summary"]["otif_percent_of_due_orders"])
        self.assertEqual(result["summary"]["otif_calculation_status"], "INCOMPLETE INPUT")

if __name__ == "__main__":
    unittest.main(verbosity=2)
