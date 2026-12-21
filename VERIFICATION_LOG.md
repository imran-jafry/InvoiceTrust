\# InvoiceTrust — Verification Log



\## Purpose



This log records the test scenarios used to evaluate invoice extraction, validation and duplicate detection.



The purpose is to identify where the prototype works, where it fails and where human intervention is necessary.



\## Test Environment



\- Application: InvoiceTrust

\- Interface: Streamlit

\- Extraction: PyMuPDF and Tesseract OCR

\- Validation: Python rules and Decimal arithmetic

\- Duplicate detection: Pandas session records

\- Test data: Synthetic invoices only



\## Test Cases



| Test | Scenario | Expected behaviour |

|---|---|---|

| T01 | Complete, correctly formatted invoice | Extract required fields and pass arithmetic validation |

| T02 | Invoice with incorrect total | Flag arithmetic inconsistency |

| T03 | Invoice with missing invoice number | Require human review |

| T04 | Duplicate vendor and invoice number | Flag possible duplicate |

| T05 | Scanned or image-based invoice | Attempt OCR extraction and allow human review |

| T06 | Invoice with a different layout | Identify extraction limitations and require manual correction |



\## Initial Development Checks



| Check | Result |

|---|---|

| Python extraction functions created | Completed |

| Sample invoice extraction function executed | Completed |

| Correct subtotal, tax and total validation example | Passed |

| Incorrect total validation example | Passed |

| Duplicate invoice detection example | Passed |

| Python syntax compilation of app.py | Passed |

| Streamlit server startup | Passed |

| Public interface opened through temporary Cloudflare link | Demonstrated |



\## Detailed Verification Results



\### T01 — Complete Invoice



Synthetic invoice:



\- Vendor: ABC OFFICE SUPPLIES

\- Invoice number: INV-2026-001

\- Invoice date: 15/12/2026

\- Subtotal: 3500

\- GST: 630

\- Total: 4130



Expected arithmetic:



3500 + 630 = 4130



Development-level extraction and arithmetic validation were executed successfully.



Full end-to-end upload verification: Pending.



\### T02 — Incorrect Total



Test values:



\- Subtotal: 3500

\- GST: 630

\- Entered total: 4500



Expected result: Human review required because the calculated total does not match the entered total.



Development-level validation example: Passed.



Full end-to-end upload verification: Pending.



\### T03 — Missing Invoice Number



Expected result: The application should flag the missing mandatory field and require human review.



Full test execution: Pending.



\### T04 — Duplicate Invoice



Expected result: A second invoice with the same vendor and invoice number as an existing session record should be flagged.



Development-level duplicate detection example: Passed.



Full end-to-end upload verification: Pending.



\### T05 — Scanned Invoice



Expected result: Tesseract OCR should attempt to extract text from an image-based invoice. Incorrect or incomplete extraction must be reviewed manually.



Full test execution: Pending.



\### T06 — Different Invoice Layout



Expected result: The extraction rules may fail when the invoice layout or field labels differ. The user should be able to correct extracted fields or request human review.



Full test execution: Pending.



\## Known Issues



1\. Rule-based extraction relies on text patterns and may not recognise every invoice layout.

2\. Vendor identification based on the first non-empty line is not reliable for all documents.

3\. Date extraction may capture unwanted text in some formats.

4\. Duplicate detection only checks records available in the current session.

5\. AI-assisted extraction requires separate API testing.

6\. OCR performance depends on document quality.



\## Conclusion



The prototype's core extraction functions, arithmetic validation examples and duplicate detection examples have been executed during development.



However, the full end-to-end verification of all six scenarios remains incomplete. Further testing with varied synthetic PDF and scanned invoices is required before claiming reliable performance.



No payment approval capability is implemented.



