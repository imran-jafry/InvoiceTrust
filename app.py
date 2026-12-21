
import streamlit as st
import pandas as pd
import fitz
import pytesseract
import re
import json
from PIL import Image
from io import BytesIO
from decimal import Decimal, InvalidOperation

st.set_page_config(
    page_title="InvoiceTrust",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 InvoiceTrust")
st.caption("AI-assisted invoice extraction and verification")

st.info(
    "InvoiceTrust assists clerks with invoice verification. "
    "It does not authorise or execute payments."
)

# -------------------------------
# Document reading
# -------------------------------

def read_invoice(file_bytes, filename):

    text = ""

    if filename.lower().endswith(".pdf"):

        pdf = fitz.open(stream=file_bytes, filetype="pdf")

        for page in pdf:
            page_text = page.get_text()
            text += page_text + "\n"

            if len(page_text.strip()) < 30:
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
                image = Image.open(BytesIO(pix.tobytes("png")))
                text += pytesseract.image_to_string(image)

        pdf.close()

    else:
        image = Image.open(BytesIO(file_bytes))
        text = pytesseract.image_to_string(image)

    return text


# -------------------------------
# Rule-based extraction
# -------------------------------

def extract_invoice_fields(text):

    lines = [x.strip() for x in text.splitlines() if x.strip()]

    def find_value(pattern):
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1).strip() if match else None

    return {
        "vendor": lines[0] if lines else None,
        "invoice_number": find_value(
            r"invoice\s*(?:no\.?|number|#)\s*[:\-]?\s*([A-Z0-9\-\/]+)"
        ),
        "invoice_date": find_value(
            r"invoice\s*date\s*[:\-]?\s*([0-9A-Za-z,\/\-. ]+)"
        ),
        "due_date": find_value(
            r"due\s*date\s*[:\-]?\s*([0-9A-Za-z,\/\-. ]+)"
        ),
        "subtotal": find_value(
            r"subtotal\s*[:\-]?\s*[₹$]?\s*([\d,]+\.?\d*)"
        ),
        "tax": find_value(
            r"(?:tax|gst)\s*[:\-]?\s*[₹$]?\s*([\d,]+\.?\d*)"
        ),
       
        "total": find_value(
              r"(?im)^\s*(?:grand\s*total|total\s*due|invoice\s*total|amount\s*payable|total)\s*[:\-]?\s*[₹$]?\s*([\d,]+\.?\d*)"
        )

    }


# -------------------------------
# Optional Gemini AI extraction
# -------------------------------

def ai_extract(text, api_key):

    from google import genai

    client = genai.Client(api_key=api_key)

    prompt = """
    Extract invoice information from the following document.

    Return only valid JSON with these keys:
    vendor, invoice_number, invoice_date, due_date,
    currency, subtotal, tax, total, line_items.

    line_items must be a list of objects with description,
    quantity, unit_price and amount.

    Use null for missing information.
    Do not invent values.

    Document:
    """ + text

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    output = response.text.strip()
    output = re.sub(r"^```(?:json)?|```$", "", output).strip()

    return json.loads(output)


# -------------------------------
# Validation
# -------------------------------

def validate_invoice(data):

    issues = []

    for field in ["vendor", "invoice_number", "invoice_date", "total"]:
        if not data.get(field):
            issues.append("Missing required field: " + field)

    def number(value):
        try:
            return Decimal(str(value).replace(",", "").replace("₹", "").strip())
        except (InvalidOperation, ValueError, TypeError):
            return None

    subtotal = number(data.get("subtotal"))
    tax = number(data.get("tax"))
    total = number(data.get("total"))

    if subtotal is not None and tax is not None and total is not None:
        if abs(subtotal + tax - total) > Decimal("0.01"):
            issues.append("Subtotal plus tax does not equal invoice total.")

    if total is not None and total <= 0:
        issues.append("Invoice total must be positive.")

    return issues


# -------------------------------
# Duplicate detection
# -------------------------------

if "records" not in st.session_state:
    st.session_state.records = []

st.sidebar.header("Settings")

api_key = st.sidebar.text_input(
    "Gemini API key (optional)",
    type="password",
    help="Used only when you choose AI extraction."
)

st.sidebar.caption(
    "Without an API key, the application uses rule-based extraction."
)

st.sidebar.subheader("Demo records")
st.sidebar.write(
    f"Previously reviewed invoices: {len(st.session_state.records)}"
)

# -------------------------------
# Upload interface
# -------------------------------

uploaded = st.file_uploader(
    "Upload supplier invoice",
    type=["pdf", "png", "jpg", "jpeg"]
)

if uploaded:

    file_bytes = uploaded.getvalue()

    with st.spinner("Reading invoice..."):
        raw_text = read_invoice(file_bytes, uploaded.name)

    if not raw_text.strip():
        st.error("Could not read invoice. Please upload a clearer document.")

    else:

        st.subheader("Document preview")
        with st.expander("View extracted document text"):
            st.text(raw_text[:10000])

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Extract using document rules"):
                st.session_state.extracted = extract_invoice_fields(raw_text)
                st.session_state.ai_used = False

        with col2:
            if st.button("Extract using Gemini AI"):
                if not api_key:
                    st.warning("Enter your Gemini API key in the sidebar.")
                else:
                    try:
                        with st.spinner("AI is extracting invoice details..."):
                            st.session_state.extracted = ai_extract(
                                raw_text, api_key
                            )
                            st.session_state.ai_used = True
                    except Exception as e:
                        st.error("AI extraction failed: " + str(e))

        if "extracted" in st.session_state:

            data = st.session_state.extracted

            st.divider()
            st.subheader("Extracted invoice information")

            st.caption(
                "Review and correct all extracted values before proceeding."
            )

            with st.form("review_form"):

                vendor = st.text_input("Vendor", value=str(data.get("vendor") or ""))
                invoice_number = st.text_input(
                    "Invoice number",
                    value=str(data.get("invoice_number") or "")
                )

                date1, date2 = st.columns(2)

                with date1:
                    invoice_date = st.text_input(
                        "Invoice date",
                        value=str(data.get("invoice_date") or "")
                    )

                with date2:
                    due_date = st.text_input(
                        "Due date",
                        value=str(data.get("due_date") or "")
                    )

                currency = st.text_input(
                    "Currency",
                    value=str(data.get("currency") or "INR")
                )

                a, b, c = st.columns(3)

                with a:
                    subtotal = st.text_input(
                        "Subtotal",
                        value=str(data.get("subtotal") or "")
                    )

                with b:
                    tax = st.text_input(
                        "Tax / GST",
                        value=str(data.get("tax") or "")
                    )

                with c:
                    total = st.text_input(
                        "Grand total",
                        value=str(data.get("total") or "")
                    )

                st.subheader("Line items")

                items = data.get("line_items") or []

                if items:
                    st.dataframe(pd.DataFrame(items), use_container_width=True)
                else:
                    st.caption(
                        "No line items extracted. Check the original invoice manually."
                    )

                st.caption("Saving these details does not authorise payment.")

                reviewed = st.checkbox(
                    "I have manually checked the invoice against the original document."
                )

                submitted = st.form_submit_button("Validate and review invoice")

            if submitted:

                corrected = {
                    "vendor": vendor.strip(),
                    "invoice_number": invoice_number.strip(),
                    "invoice_date": invoice_date.strip(),
                    "due_date": due_date.strip(),
                    "currency": currency.strip(),
                    "subtotal": subtotal,
                    "tax": tax,
                    "total": total,
                    "line_items": items
                }

                issues = validate_invoice(corrected)

                duplicate = any(
                    str(r["vendor"]).strip().lower() == vendor.strip().lower()
                    and str(r["invoice_number"]).strip().lower()
                    == invoice_number.strip().lower()
                    for r in st.session_state.records
                )

                if duplicate:
                    issues.append("Potential duplicate invoice detected.")

                st.divider()
                st.subheader("Verification report")

                if issues:
                    st.error("HUMAN REVIEW REQUIRED")

                    for issue in issues:
                        st.warning(issue)

                elif not reviewed:
                    st.warning(
                        "Manual review not confirmed. Do not proceed."
                    )

                else:
                    st.success(
                        "Checks passed and manual review confirmed. "
                        "This is not payment authorisation."
                    )

                if not issues and reviewed:
                    if not any(
                        r["invoice_number"] == invoice_number
                        and r["vendor"].lower() == vendor.lower()
                        for r in st.session_state.records
                    ):
                        st.session_state.records.append(corrected)

                st.session_state.last_issues = issues

                st.subheader("Current invoice record")
                st.json(corrected)

# -------------------------------
# Previous invoice records
# -------------------------------

st.divider()
st.subheader("Invoice register")

if st.session_state.records:

    df = pd.DataFrame(st.session_state.records)

    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download invoice register (CSV)",
        csv,
        "invoice_register.csv",
        "text/csv"
    )

else:
    st.info("No invoices have been reviewed in this session.")

st.caption(
    "InvoiceTrust prototype | Synthetic testing only | "
    "No connection to a real payment system."
)
