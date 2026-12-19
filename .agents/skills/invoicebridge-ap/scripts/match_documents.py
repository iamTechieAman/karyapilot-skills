#!/usr/bin/env python3
"""Deterministic three-way AP checks for normalized JSON. No network or ERP writes."""
from __future__ import annotations
import argparse, json, sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

SEVERITIES={'supplier_mismatch':'HIGH','currency_mismatch':'HIGH','quantity_overage':'HIGH','price_variance':'MEDIUM','amount_arithmetic':'MEDIUM','receipt_missing':'HIGH','po_missing':'HIGH','line_mapping':'MEDIUM','tax_review':'MEDIUM','duplicate_suspected':'MEDIUM','supplier_missing':'HIGH','currency_missing':'HIGH'}

def dec(value, field):
    try: return Decimal(str(value))
    except (InvalidOperation, TypeError): raise ValueError(f'{field} must be numeric, got {value!r}')

def q(value, places):
    quantum=Decimal('1').scaleb(-places)
    return value.quantize(quantum, rounding=ROUND_HALF_UP)

def match_bundle(data):
    invoice=data.get('invoice') or {}; po=data.get('purchase_order') or None
    policy=data.get('policy') or {}
    places=int(policy.get('currency_minor_units',2))
    if places<0 or places>6: raise ValueError('currency_minor_units must be between 0 and 6')
    qty_tol=dec(policy.get('quantity_tolerance',0),'quantity_tolerance')
    price_tol=dec(policy.get('unit_price_tolerance',0),'unit_price_tolerance')
    amount_tol=dec(policy.get('amount_tolerance',0),'amount_tolerance')
    if min(qty_tol,price_tol,amount_tol) < 0: raise ValueError('tolerances must be non-negative')
    exceptions=[]; lines=[]
    def add(code, message, source_refs=None, observed=None, expected=None):
        exceptions.append({'id':f'EX-{len(exceptions)+1:03d}','category':code,'severity':SEVERITIES.get(code,'LOW'),'message':message,'source_refs':source_refs or [],'observed':str(observed) if observed is not None else None,'expected':str(expected) if expected is not None else None})
    if not invoice: raise ValueError('invoice object is required')
    if not invoice.get('invoice_number'): add('line_mapping','Invoice number is missing.',['invoice'])
    if not po: add('po_missing','Purchase order was not supplied.',['invoice']); overall='INSUFFICIENT EVIDENCE'
    else:
        if not invoice.get('supplier_id') or not po.get('supplier_id'):
            add('supplier_missing','Supplier stable ID is missing from invoice or PO; name similarity is not identity proof.',['invoice','purchase_order'])
        elif invoice.get('supplier_id') != po.get('supplier_id'):
            add('supplier_mismatch','Invoice supplier ID does not exactly match PO supplier ID.',['invoice','purchase_order'],invoice.get('supplier_id'),po.get('supplier_id'))
        if not invoice.get('currency') or not po.get('currency'):
            add('currency_missing','Currency code is missing from invoice or PO.',['invoice','purchase_order'])
        elif invoice.get('currency') != po.get('currency'):
            add('currency_mismatch','Invoice and PO currencies differ; do not aggregate amounts.',['invoice','purchase_order'],invoice.get('currency'),po.get('currency'))
    # Header amount arithmetic is checked only when all components are available.
    required=['subtotal','tax','freight','discount','total']
    if all(k in invoice for k in required):
        calc=q(dec(invoice['subtotal'],'subtotal')+dec(invoice['tax'],'tax')+dec(invoice['freight'],'freight')-dec(invoice['discount'],'discount'),places)
        stated=q(dec(invoice['total'],'total'),places)
        if abs(calc-stated)>amount_tol: add('amount_arithmetic','Invoice total does not equal subtotal + tax + freight - discount.',['invoice'],stated,calc)
    else: add('amount_arithmetic','Invoice header is missing one or more arithmetic fields.',['invoice'])
    po_lines={str(x.get('po_line_id')):x for x in (po or {}).get('lines',[]) if x.get('po_line_id') is not None}
    receipt_totals={}
    for r in data.get('receipts') or []:
        key=str(r.get('po_line_id'))
        if 'accepted_quantity' in r: receipt_totals[key]=receipt_totals.get(key,Decimal('0'))+dec(r['accepted_quantity'],'accepted_quantity')
    seen=set()
    for inv_line in invoice.get('lines') or []:
        line_id=str(inv_line.get('po_line_id',''))
        state={'invoice_line_id':line_id,'status':'MATCH','checks':[]}
        if not line_id or line_id not in po_lines:
            state['status']='MISSING EVIDENCE'; state['checks'].append('No exact PO line mapping.'); add('line_mapping','Invoice line has no exact PO line reference or matching PO line.',['invoice','purchase_order'],line_id,None)
        elif line_id in seen:
            state['status']='MANUAL REVIEW'; state['checks'].append('Duplicate invoice line reference.'); add('line_mapping','Multiple invoice lines map to the same PO line; verify split billing.',['invoice','purchase_order'],line_id,'unique or approved split')
        else:
            seen.add(line_id); pl=po_lines[line_id]
            for field, invkey, pokey in [('sku','sku','sku'),('unit','unit','unit')]:
                if inv_line.get(invkey)!=pl.get(pokey):
                    state['status']='VARIANCE'; state['checks'].append(f'{field} mismatch.'); add('line_mapping',f'{field} mismatch for PO line {line_id}.',['invoice','purchase_order'],inv_line.get(invkey),pl.get(pokey))
            if 'quantity' not in inv_line or 'ordered_quantity' not in pl:
                state['status']='MISSING EVIDENCE'; state['checks'].append('Invoice or PO quantity is missing.'); add('line_mapping',f'Quantity evidence is missing for PO line {line_id}.',['invoice','purchase_order'])
            qty=dec(inv_line.get('quantity',0),'invoice quantity'); ordered=dec(pl.get('ordered_quantity',0),'ordered_quantity')
            if qty-ordered>qty_tol:
                state['status']='VARIANCE'; state['checks'].append('Invoiced quantity exceeds ordered quantity.'); add('quantity_overage',f'Invoice quantity exceeds ordered quantity for PO line {line_id}.',['invoice','purchase_order'],qty,ordered)
            if line_id not in receipt_totals:
                if state['status']=='MATCH': state['status']='MISSING EVIDENCE'
                state['checks'].append('Accepted receipt quantity not supplied.'); add('receipt_missing',f'No accepted receipt evidence for PO line {line_id}.',['invoice','purchase_order','receipts'])
            elif qty-receipt_totals[line_id]>qty_tol:
                state['status']='VARIANCE'; state['checks'].append('Invoiced quantity exceeds accepted quantity.'); add('quantity_overage',f'Invoice quantity exceeds accepted receipt quantity for PO line {line_id}.',['invoice','receipts'],qty,receipt_totals[line_id])
            if 'unit_price' not in inv_line or 'unit_price' not in pl:
                state['status']='MISSING EVIDENCE'; state['checks'].append('Invoice or PO unit price is missing.'); add('line_mapping',f'Unit-price evidence is missing for PO line {line_id}.',['invoice','purchase_order'])
            price=dec(inv_line.get('unit_price',0),'invoice unit_price'); po_price=dec(pl.get('unit_price',0),'PO unit_price')
            if abs(price-po_price)>price_tol:
                state['status']='VARIANCE'; state['checks'].append('Unit price differs from PO.'); add('price_variance',f'Unit price differs for PO line {line_id}.',['invoice','purchase_order'],price,po_price)
            if inv_line.get('tax_rate') != pl.get('tax_rate'):
                if state['status']=='MATCH': state['status']='MANUAL REVIEW'
                state['checks'].append('Tax rate differs; finance/tax review required.'); add('tax_review',f'Tax rate differs for PO line {line_id}; do not infer legal treatment.',['invoice','purchase_order'],inv_line.get('tax_rate'),pl.get('tax_rate'))
        lines.append(state)
    # Duplicate invoice-number checks use supplied history; this flags candidates, never fraud.
    def norm_inv(value):
        return ''.join(str(value or '').upper().split())
    for prior in data.get('prior_invoices') or []:
        if (prior.get('supplier_id') == invoice.get('supplier_id') and
            norm_inv(prior.get('invoice_number')) == norm_inv(invoice.get('invoice_number')) and
            prior.get('invoice_number')):
            add('duplicate_suspected','Supplier ID and normalized invoice number match a prior invoice record; human verification is required.',['invoice','prior_invoices'],invoice.get('invoice_number'),prior.get('invoice_number'))
    # Payment calculation only counts settled / cleared records in same currency.
    pay_rows=[p for p in (data.get('payments') or []) if p.get('invoice_number')==invoice.get('invoice_number')]
    settled=[p for p in pay_rows if str(p.get('status','')).upper() in {'SETTLED','CLEARED'}]
    other=[p for p in pay_rows if p not in settled]
    paid=sum((dec(p.get('amount',0),'payment amount') for p in settled if p.get('currency')==invoice.get('currency')),Decimal('0'))
    cross_currency=[p for p in settled if p.get('currency')!=invoice.get('currency')]
    total=dec(invoice['total'],'invoice total') if 'total' in invoice else None
    payment_status=('MISSING EVIDENCE' if total is None else ('UNPAID' if paid==0 else ('PARTIALLY PAID' if paid<total else ('OVERPAID' if paid>total else 'PAID'))))
    if cross_currency: add('currency_mismatch','Settled payment record uses a different currency and was excluded from total.',['payments','invoice'])
    if other: pass # pending/failed/reversed items do not count as settled payments
    if not po: overall='INSUFFICIENT EVIDENCE'
    elif exceptions: overall='EXCEPTIONS FOUND'
    elif any(x['status']!='MATCH' for x in lines): overall='EXCEPTIONS FOUND'
    else: overall='MATCHED'
    outstanding=max(total-paid,Decimal('0')) if total is not None else None
    overpaid=max(paid-total,Decimal('0')) if total is not None else None
    supplier_status=('MISSING EVIDENCE' if not po or not invoice.get('supplier_id') or not po.get('supplier_id') else ('MATCH' if invoice.get('supplier_id')==po.get('supplier_id') else 'VARIANCE'))
    currency_status=('MISSING EVIDENCE' if not po or not invoice.get('currency') or not po.get('currency') else ('MATCH' if invoice.get('currency')==po.get('currency') else 'VARIANCE'))
    return {'overall_status':overall,'invoice_number':invoice.get('invoice_number'),'currency':invoice.get('currency'),'header_checks':{'supplier_id':supplier_status,'currency':currency_status},'line_checks':lines,'payment_summary':{'status':payment_status if pay_rows else 'MISSING EVIDENCE','settled_amount':str(paid),'outstanding_amount':str(outstanding) if outstanding is not None else None,'overpayment_amount':str(overpaid) if overpaid is not None else None,'currency':invoice.get('currency'),'non_settled_records':len(other)},'exceptions':exceptions,'limitations':['Document authenticity is not established.','Tax treatment requires qualified finance/tax review.','No payment, ERP posting, supplier-master change or external network operation is performed.']}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('input',type=Path); ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    try:
        data=json.loads(args.input.read_text(encoding='utf-8')); result=match_bundle(data)
    except (OSError,ValueError,json.JSONDecodeError) as e:
        print(f'ERROR: {e}',file=sys.stderr); return 2
    out=json.dumps(result,indent=2,ensure_ascii=False)
    if args.output: args.output.write_text(out+'\n',encoding='utf-8')
    else: print(out)
    return 0
if __name__=='__main__': sys.exit(main())
