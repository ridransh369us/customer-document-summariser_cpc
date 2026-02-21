import streamlit as st
from openai import OpenAI
import tempfile
import PyPDF2

# Page configuration
st.set_page_config(page_title="Customer Document Summariser", layout="wide")

st.title("📄 Customer Document Summarisation Tool")
st.markdown("Upload your business document and receive a simplified customer-friendly summary.")

# Secure API key from Streamlit secrets
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

uploaded_file = st.file_uploader("Upload PDF Document", type=["pdf"])

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

if uploaded_file is not None:
    with st.spinner("Extracting document content..."):
        document_text = extract_text_from_pdf(uploaded_file)

    if st.button("Generate Summary"):
        with st.spinner("Generating AI Summary..."):

            prompt = f"""
You are a customer-friendly legal and financial document simplification expert.

Simplify the following document into easy-to-understand language.

Provide output in this structured format:

1. Key Points
2. Important Dates
3. Charges / Fees
4. Risks
5. Customer Obligations
6. Benefits
7. Action Items

Document:
{document_text}
"""

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You simplify complex business documents."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3
            )

            summary = response.choices[0].message.content
            st.subheader("📌 Simplified Summary")
            st.write(summary)
