# SupplyChain Signal Matching Rules

## Evidence priority
1. Approved PO and valid change order.
2. Supplier ASN/dispatch advice with stable PO and line references.
3. Carrier milestone export with event ID, source and timezone-aware time.
4. Buyer-side GRN or service acceptance record.
5. Emails are context only; they do not silently replace approved records.

## Identity and quantities
- PO number, supplier ID, shipment ID and PO line ID are explicit keys.
- Display name or SKU description similarity is not identity evidence.
- Unknown or mismatched shipment references remain orphaned.
- Split shipments aggregate only by exact PO line and unit.
- Shipped quantity is shipment-line sum; accepted quantity is buyer-receipt sum.
- Open quantity = max(ordered quantity - accepted quantity, 0).
- Shipped > ordered and accepted > shipped are separate exceptions.
- Apply only explicitly supplied organization tolerance; default is zero.

## Time and events
- All timestamps must be ISO-8601 with explicit timezone offsets.
- Keep requested delivery, supplied ETA, carrier DELIVERED and buyer accepted_at separate.
- Latest milestone is not an ETA.
- A late delivery is established only from a supplied delivered milestone or accepted receipt compared with the valid PO commitment plus explicit grace.
- A stale feed is a freshness issue, not proof of physical delay.
- Ignore future event rows in an as-of report and flag them for review.

## Document completeness
Required document names come only from user policy/contract. PRESENT or VERIFIED satisfies a requirement; absent/unreadable/unverified remains an exception. Do not infer customs, safety, insurance or Incoterm requirements.

## OTIF denominator
- Report as-of time is required.
- Denominator includes every supplied PO whose requested delivery time is at or before as-of time.
- Overdue open POs remain in the denominator and fail OTIF.
- Future-due POs are excluded until due.
- On-time-in-full means every ordered line is accepted within quantity tolerance and final relevant acceptance is no later than commitment plus approved grace.
- If no PO is due, report NOT CALCULATED.
- Always show numerator, denominator and dataset limitations. This is not a supplier certification.
