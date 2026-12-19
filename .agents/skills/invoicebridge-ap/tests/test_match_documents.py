import importlib.util, json, unittest
from pathlib import Path
HERE=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('matcher', HERE/'scripts'/'match_documents.py')
matcher=importlib.util.module_from_spec(spec); spec.loader.exec_module(matcher)
SAMPLE=json.loads((HERE/'assets'/'sample-input.json').read_text())

class APMatchTests(unittest.TestCase):
    def test_sample_flags_partial_payment_only(self):
        r=matcher.match_bundle(SAMPLE)
        self.assertEqual(r['overall_status'],'MATCHED')
        self.assertEqual(r['payment_summary']['status'],'PARTIALLY PAID')
    def test_missing_po_is_insufficient_evidence(self):
        d=dict(SAMPLE); d['purchase_order']=None
        r=matcher.match_bundle(d)
        self.assertEqual(r['overall_status'],'INSUFFICIENT EVIDENCE')
    def test_over_order_quantity_flags_high(self):
        d=json.loads(json.dumps(SAMPLE)); d['invoice']['lines'][0]['quantity']=3
        r=matcher.match_bundle(d)
        self.assertEqual(r['overall_status'],'EXCEPTIONS FOUND')
        self.assertTrue(any(x['category']=='quantity_overage' for x in r['exceptions']))
    def test_currency_mismatch_is_reported(self):
        d=json.loads(json.dumps(SAMPLE)); d['invoice']['currency']='EUR'
        r=matcher.match_bundle(d)
        self.assertTrue(any(x['category']=='currency_mismatch' for x in r['exceptions']))
    def test_pending_payment_not_counted(self):
        d=json.loads(json.dumps(SAMPLE)); d['payments'][0]['status']='PENDING'
        r=matcher.match_bundle(d)
        self.assertEqual(r['payment_summary']['settled_amount'],'0')
        self.assertEqual(r['payment_summary']['status'],'UNPAID')
    def test_missing_receipt_not_assumed(self):
        d=json.loads(json.dumps(SAMPLE)); d['receipts']=[]
        r=matcher.match_bundle(d)
        self.assertTrue(any(x['category']=='receipt_missing' for x in r['exceptions']))
    def test_prior_invoice_duplicate_candidate(self):
        d=json.loads(json.dumps(SAMPLE)); d['prior_invoices']=[{'supplier_id':'SUP-SYN-001','invoice_number':'inv-syn-1001'}]
        r=matcher.match_bundle(d)
        self.assertTrue(any(x['category']=='duplicate_suspected' for x in r['exceptions']))
    def test_negative_tolerance_rejected(self):
        d=json.loads(json.dumps(SAMPLE)); d['policy']['amount_tolerance']=-0.01
        with self.assertRaises(ValueError): matcher.match_bundle(d)
    def test_missing_supplier_id_is_not_a_match(self):
        d=json.loads(json.dumps(SAMPLE)); d['invoice']['supplier_id']=None
        r=matcher.match_bundle(d)
        self.assertEqual(r['header_checks']['supplier_id'],'MISSING EVIDENCE')

if __name__=='__main__': unittest.main(verbosity=2)
