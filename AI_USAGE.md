\# AI Usage Disclosure



\## Purpose



AI tools were used during the development of InvoiceTrust as a development assistant and as an optional component of the invoice extraction workflow.



\## AI Assistance During Development



ChatGPT was used to assist with:



\- Breaking down the challenge into smaller implementation steps.

\- Understanding PDF text extraction and OCR.

\- Developing Python extraction and validation functions.

\- Structuring the Streamlit application.

\- Identifying possible edge cases.

\- Preparing documentation and test scenarios.

\- Troubleshooting development and deployment issues.



The developer reviewed and executed code during implementation.



\## AI-Assisted Invoice Extraction



The application includes an optional Google Gemini API integration.



The intended workflow is:



1\. Extract text from an uploaded invoice.

2\. Send the extracted text to Gemini when the user enables AI extraction.

3\. Request structured invoice fields in JSON format.

4\. Display extracted fields for user review.

5\. Apply validation rules before recording an invoice.



The AI integration requires a valid API key.



\*\*Verification status:\*\* The Gemini integration has been included in the application code, but successful end-to-end API execution has not yet been verified.



\## Human Oversight



AI-generated information is not automatically considered accurate.



The user remains responsible for:



\- Checking invoice information against the original document.

\- Correcting inaccurate extracted values.

\- Reviewing arithmetic inconsistencies.

\- Investigating possible duplicates.

\- Deciding whether an invoice can proceed through the organisation's approval workflow.



InvoiceTrust does not authorise payments.



\## Data Privacy



The prototype uses synthetic invoice data for demonstration.



When Gemini extraction is enabled, extracted invoice text is sent to Google's external AI service. Real supplier documents should not be submitted without appropriate organisational approval and data-protection safeguards.



\## Limitations



AI extraction may:



\- Misread invoice numbers or dates.

\- Confuse subtotal, tax and total amounts.

\- Miss line items.

\- Return incomplete or incorrectly structured information.

\- Produce values that require manual verification.



The application therefore combines extraction with deterministic validation and human review.



\## Transparency Statement



AI was used to support development and is offered as an optional extraction method. The project is a human-assisted invoice verification prototype, not an autonomous financial decision-making system.



