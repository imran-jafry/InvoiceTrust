# InvoiceTrust

### AI-Assisted Invoice Extraction and Verification

InvoiceTrust is a prototype designed to help accounts teams review supplier invoices more efficiently by extracting important information from PDF documents and scanned images.

Instead of manually retyping invoice information, a clerk can upload an invoice, review extracted fields, check arithmetic consistency and identify possible duplicate invoices.

**InvoiceTrust assists human reviewers. It does not approve invoices or authorise payments.**

## Live Demo

**Try InvoiceTrust:** https://invoicetrust-mgjzyz5nyeagyc7xqzvaq8.streamlit.app/

**Demo video:** https://drive.google.com/file/d/1uTGWSsV5Qs6CE7mf_PfxSlGW7yKvxuLv/view?usp=sharing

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

**Upload → Extract → Review → Validate → Duplicate Check → Record**

The application separates information extraction from human verification. Extracted information should never automatically be treated as verified information.

## Validation Rules

The prototype checks:

- Presence of vendor name.
- Presence of invoice number.
- Presence of invoice date.
- Presence of total amount.
- Whether subtotal plus tax equals the total, when those values are available.
- Whether the invoice number and vendor match an existing record in the current session.

Invoices with missing or inconsistent information require human review.

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/InvoiceTrust.git
cd InvoiceTrust
```

Replace `YOUR_USERNAME` with your actual GitHub username.

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

Install the Tesseract OCR engine separately if it is not already installed.

### 3. Run the application

```bash
streamlit run app.py
```

### 4. Optional AI extraction

A Google Gemini API key can be entered in the application sidebar to enable AI-assisted extraction, if configured.

Do not upload confidential supplier invoices to an external AI service without appropriate authorisation.

## Design Decisions

- **Human oversight:** The application does not make payment decisions.
- **Validation before recording:** Missing information and arithmetic inconsistencies are flagged.
- **Duplicate awareness:** Existing session records are checked before a new invoice is recorded.
- **Editable extraction:** Users can correct extracted information.
- **Optional AI:** AI-assisted extraction is an additional method, not a replacement for verification.

## Limitations

- Duplicate records are stored in session memory and are not persistent across sessions.
- Duplicate matching is based on vendor and invoice number, not a complete supplier-payment database.
- OCR accuracy depends on scan quality.
- Rule-based extraction may fail when invoice layouts differ.
- Line-item extraction is not comprehensive in rule-based mode.
- AI extraction depends on an available API key and external service; end-to-end AI functionality requires separate verification.
- No accounting-system integration or payment processing is implemented.
- This prototype has not been validated for production use.

## Intended Users

Accounts clerks, finance teams and public-sector procurement teams who need assistance reviewing supplier invoices.

## Project Status

Early-stage functional prototype. Further testing, persistent storage, stronger duplicate detection and security controls are required before operational deployment.

## Disclaimer

InvoiceTrust is a demonstration project built for the SmartDocs early-career problem-solving challenge. It is not a production financial-control system.
