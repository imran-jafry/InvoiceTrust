\# Questions and Assumptions



\## Questions I Would Ask the Council



Before deploying InvoiceTrust in a real accounts department, I would clarify the following:



1\. \*\*Invoice formats:\*\* What types of invoices are received most frequently? Are they digitally generated PDFs, scanned documents, photographs or a mixture?



2\. \*\*Supplier identification:\*\* Does the council maintain an approved supplier database containing standard supplier names and unique supplier IDs?



3\. \*\*Duplicate detection:\*\* Should duplicate detection consider only the supplier and invoice number, or also invoice amount, date, purchase order number and other identifiers?



4\. \*\*Tax rules:\*\* Are there specific tax rules, currencies or rounding requirements that the system must support?



5\. \*\*Approval workflow:\*\* Who is responsible for verifying an invoice before it proceeds to payment?



6\. \*\*Data privacy:\*\* Can invoice information be processed using external AI services, or must all processing remain within council-controlled infrastructure?



7\. \*\*Record retention:\*\* How long must invoice records and verification histories be retained?



8\. \*\*Integration:\*\* Does the council already use an accounting, procurement or enterprise resource planning system?



\## Assumptions Made for This Prototype



Since detailed operational requirements were not provided, I made the following assumptions:



\- The user is an accounts clerk responsible for reviewing supplier invoices.

\- Invoices can be uploaded as PDF documents or image files.

\- The prototype supports common invoice fields such as vendor, invoice number, invoice date, due date, subtotal, tax and total.

\- The first non-empty line of extracted text is treated as the vendor name in the basic extraction approach.

\- Invoice numbers are used as an important identifier for duplicate checks.

\- Subtotal plus tax should equal the invoice total when both values are available.

\- Missing or inconsistent information should trigger human review.

\- Extracted information must be editable before it is recorded.

\- AI-assisted extraction is optional.

\- Synthetic invoices are used for demonstration and testing.



\## Important Design Decisions



\### 1. Extraction is not verification



An OCR engine or AI model can extract incorrect information. Therefore, extracted fields are presented for human review.



\### 2. Human review takes priority



An invoice with missing fields, inconsistent totals or a potential duplicate should not be treated as automatically approved.



\### 3. Duplicate detection is a warning



A matching vendor and invoice number can indicate a duplicate, but it does not prove that two invoices are identical or that a payment has already occurred.



\### 4. AI must not be treated as authoritative



AI-generated fields may contain errors or unsupported values. The user must verify them against the original invoice.



\### 5. Privacy matters



Real supplier invoices may contain confidential financial and personal information. External AI processing should only be enabled after the organisation approves the data-processing arrangement.



\## Future Improvements



\- Supplier master-data integration.

\- Persistent invoice database.

\- Stronger duplicate detection.

\- Purchase order matching.

\- More robust line-item extraction.

\- User authentication and role-based access.

\- Audit logs recording every correction and verification.

\- Integration with existing finance and procurement systems.



