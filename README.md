# InvoiceTrust

### AI-Assisted Invoice Extraction and Verification

InvoiceTrust is a prototype designed to help accounts teams review supplier invoices more efficiently by extracting important information from PDF documents and scanned images.

Instead of manually retyping invoice information, a clerk can upload an invoice, review extracted fields, check arithmetic consistency and identify possible duplicate invoices.

**InvoiceTrust assists human reviewers. It does not approve invoices or authorise payments.**

## Live Demo

**Try InvoiceTrust:** https://invoicetrust-mgjzyz5nyeagyc7xqzvaq8.streamlit.app/

**Source Code:** Available in this GitHub repository.

## The Problem

Accounts teams may receive hundreds of supplier invoices in PDF or scanned-image format. Manual data entry can lead to:

- Incorrect invoice numbers and dates.
- Errors in subtotal, tax and total amounts.
- Repeated processing of the same invoice.
- Delays caused by manual verification.

A duplicate payment can create financial and operational problems.

## The Proposed Solution

InvoiceTrust provides a simple interface where a user can:

1. Upload an invoice in PDF or image format.
2. Extract invoice information using text extraction and OCR.
3. Optionally use Google Gemini for AI-assisted extraction when configured.
4. Review and edit extracted invoice fields.
5. Validate mandatory fields and arithmetic consistency.
6. Check for possible duplicate invoices.
7. Record manually reviewed invoices within the current application session.
8. Download the invoice register as a CSV file.

## Technology Stack

- Python
- Streamlit
- PyMuPDF
- Tesseract OCR
- Pandas
- Pillow
- Google Gemini API (optional)

## How It Works

**Upload
