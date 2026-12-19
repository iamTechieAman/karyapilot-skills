import copy
import importlib.util
import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("matcher", HERE / "scripts" / "match_documents.py")
matcher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(matcher)
SAMPLE = json.loads((HERE / "assets" / "sample-input.json").read_text())

class APMatchTests(unittest.TestCase):
    def data(self):
        return copy.deepcopy(SAMPLE)

    def test_sample_three_way_match_and_partial_payment(self):
        result = matcher.match_bundle(SAMPLE)
        self.assertEqual(result["overall_status"], "MATCHED")
        self.assertEqual(result["payment_summary"]["status"], "PARTIALLY PAID")

    def test_missing_po_is_insufficient_evidence(self):
        data = self.data()
        data["purchase_order"] = None
        self.assertEqual(matcher.match_bundle(data)["overall_status"], "INSUFFICIENT EVIDENCE")

    def test_over_order_quantity_flags_exception(self):
        data = self.data()
        data["invoice"]["lines"][0]["quantity"] = 3
        result = matcher.match_bundle(data)
        self.assertEqual(result["overall_status"], "EXCEPTIONS FOUND")
        self.assertTrue(any(row["category"] == "quantity_overage" for row in result["exceptions"]))

    def test_currency_mismatch_is_reported(self):
        data = self.data()
        data["invoice"]["currency"] = "EUR"
        result = matcher.match_bundle(data)
        self.assertTrue(any(row["category"] == "currency_mismatch" for row in result["exceptions"]))

    def test_pending_payment_not_counted(self):
        data = self.data()
        data["payments"][0]["status"] = "PENDING"
        result = matcher.match_bundle(data)
        self.assertEqual(result["payment_summary"]["settled_amount"], "0.00")
        self.assertEqual(result["payment_summary"]["status"], "UNPAID")

    def test_missing_receipt_not_assumed(self):
        data = self.data()
        data["receipts"] = []
        result = matcher.match_bundle(data)
        self.assertTrue(any(row["category"] == "receipt_missing" for row in result["exceptions"]))

    def test_prior_invoice_duplicate_candidate(self):
        data = self.data()
        data["prior_invoices"] = [{"supplier_id": "SUP-SYN-001", "invoice_number": "inv-syn-1001"}]
        result = matcher.match_bundle(data)
        self.assertTrue(any(row["category"] == "duplicate_suspected" for row in result["exceptions"]))

    def test_negative_tolerance_rejected(self):
        data = self.data()
        data["policy"]["amount_tolerance"] = -0.01
        with self.assertRaises(ValueError):
            matcher.match_bundle(data)

    def test_missing_supplier_id_is_not_a_match(self):
        data = self.data()
        data["invoice"]["supplier_id"] = None
        result = matcher.match_bundle(data)
        self.assertEqual(result["header_checks"]["supplier_id"], "MISSING EVIDENCE")

    def test_line_net_mismatch_is_detected(self):
        data = self.data()
        data["invoice"]["lines"][0]["line_net_amount"] = 190
        result = matcher.match_bundle(data)
        self.assertTrue(any(row["category"] == "amount_arithmetic" for row in result["exceptions"]))

    def test_header_subtotal_must_match_line_extensions(self):
        data = self.data()
        data["invoice"]["subtotal"] = 210
        data["invoice"]["total"] = 230
        result = matcher.match_bundle(data)
        self.assertTrue(any("Sum of calculated line net amounts" in row["message"] for row in result["exceptions"]))

    def test_overpayment_is_high_severity_exception(self):
        data = self.data()
        data["payments"][0]["amount"] = 300
        result = matcher.match_bundle(data)
        row = next(x for x in result["exceptions"] if x["category"] == "payment_overage")
        self.assertEqual(row["severity"], "HIGH")

    def test_payment_for_different_supplier_is_excluded(self):
        data = self.data()
        data["payments"][0]["supplier_id"] = "SUP-OTHER"
        result = matcher.match_bundle(data)
        self.assertEqual(result["payment_summary"]["settled_amount"], "0.00")
        self.assertEqual(result["payment_summary"]["status"], "MISSING EVIDENCE")
        self.assertEqual(result["payment_summary"]["excluded_different_supplier_records"], 1)

    def test_empty_invoice_lines_never_return_matched(self):
        data = self.data()
        data["invoice"]["lines"] = []
        self.assertEqual(matcher.match_bundle(data)["overall_status"], "EXCEPTIONS FOUND")

    def test_non_finite_tolerance_rejected(self):
        data = self.data()
        data["policy"]["amount_tolerance"] = "NaN"
        with self.assertRaises(ValueError):
            matcher.match_bundle(data)

    def test_payment_without_supplier_id_is_not_counted(self):
        data = self.data()
        data["payments"][0].pop("supplier_id")
        result = matcher.match_bundle(data)
        self.assertEqual(result["payment_summary"]["settled_amount"], "0.00")
        self.assertEqual(result["payment_summary"]["excluded_unknown_supplier_records"], 1)

    def test_invoice_unit_price_mismatch_detected(self):
        data = self.data()
        data["invoice"]["lines"][0]["unit_price"] = 101
        result = matcher.match_bundle(data)
        self.assertTrue(any(row["category"] == "price_variance" for row in result["exceptions"]))

    def test_line_gross_arithmetic_mismatch_detected(self):
        data = self.data()
        data["invoice"]["lines"][0]["line_gross_amount"] = 225
        result = matcher.match_bundle(data)
        self.assertTrue(any(row["category"] == "amount_arithmetic" for row in result["exceptions"]))

    def test_line_tax_sum_mismatch_detected(self):
        data = self.data()
        data["invoice"]["tax"] = 21
        data["invoice"]["total"] = 221
        result = matcher.match_bundle(data)
        self.assertTrue(any("Sum of line tax amounts" in row["message"] for row in result["exceptions"]))

if __name__ == "__main__":
    unittest.main(verbosity=2)
