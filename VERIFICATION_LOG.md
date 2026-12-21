## Detailed Verification Results

### T01 — Complete Invoice

- Vendor: ABC OFFICE SUPPLIES
- Invoice number: INV-2026-001
- Invoice date: 15/12/2026
- Subtotal: ₹3,500
- GST: ₹630
- Total: ₹4,130

Result: Required fields extracted correctly. Arithmetic validation passed. Manual review was confirmed.

Status: PASS

### T02 — Incorrect Total

- Vendor: CITY STATIONERY
- Invoice number: CS-2026-014
- Subtotal: ₹1,500
- GST: ₹270
- Entered total: ₹2,000

Result: Application correctly flagged the mismatch because ₹1,500 + ₹270 = ₹1,770, not ₹2,000.

Status: PASS

### T03 — Missing Invoice Number

Result: Application correctly identified the missing invoice number and required human review.

Status: PASS

### T04 — Duplicate Invoice

Result: Application correctly detected a potential duplicate using the same vendor and invoice number as T01 within the current session.

Status: PASS

### T05 — Scanned Invoice

- Vendor: RIVERBEND TRADERS
- Invoice number: RB-2026-077
- Invoice date: 19/12/2026
- Subtotal: ₹1,500
- GST: ₹270
- Total: ₹1,770

Result: OCR extracted the invoice details and arithmetic validation passed. Manual-review confirmation has not yet been verified.

Status: PARTIAL

### T06 — Different Invoice Layout

- Vendor: NORTHSTAR FACILITIES
- Total: ₹5,900

Result: Application extracted the vendor and total but failed to extract several other fields, including invoice number, invoice date, due date, subtotal and tax. The application correctly required human review.

Status: PARTIAL — EXTRACTION FAILURE

## Known Issues

1. Rule-based extraction relies on text patterns and may not recognise every invoice layout.
2. Vendor identification based on the first non-empty line is not reliable for all documents.
3. Alternative invoice labels can cause extraction failures.
4. Duplicate detection only checks records available in the current session.
5. AI-assisted extraction requires separate API testing.
6. OCR performance depends on document quality.
7. Line-item extraction is incomplete in rule-based mode.

## Conclusion

The prototype has been tested against six synthetic invoice scenarios. It successfully handled standard invoice extraction, arithmetic mismatches, missing required fields and duplicate detection within the current session.

OCR successfully extracted the scanned invoice in T05, although manual-review confirmation remains unverified. T06 exposed limitations in handling alternative invoice labels.

The application is a prototype and requires human verification. It does not approve or execute payments.
