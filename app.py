
import streamlit as st
import pandas as pd
import numpy as np
from pypdf import PdfReader

from google import genai
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

from data_cleaning import clean_claims_data
from claims_processing import process_claims

st.set_page_config(
    page_title="Healthcare AI Claims Assistant",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Healthcare AI Claims Assistant")
st.write("AI-powered healthcare claims processing and policy assistance.")

import os

api_key = os.getenv("GEMINI_API_KEY")

try:
    if "GEMINI_API_KEY" in st.secrets:
        api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

if not api_key:
    st.error("Gemini API key is not configured.")
    st.stop()


client = genai.Client(api_key=api_key)


def load_resources():
    with open("healthcare_policy.txt", "r") as file:
        policy_text = file.read()

    import re
    chunks = re.split(r'(?m)(?=^\d+\.\s)', policy_text)
    chunks = [chunk.strip() for chunk in chunks if chunk.strip()]

    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(chunks)

    return model, chunks, embeddings

model, chunks, embeddings = load_resources()


data = {
    "claim_id": ["CLM1001", "CLM1002", "CLM1003", "CLM1004", "CLM1001"],
    "patient_name": ["John", "David", "Sarah", "Michael", "John"],
    "claim_amount": [5000, 8000, None, -12000, 5000],
    "claim_status": ["Approved", "Denied", "Approved", "Denied", "Approved"]
}

df = pd.DataFrame(data)

cleaned_df = clean_claims_data(df)
results = process_claims(cleaned_df)

approved, denied, review, approved_total, denied_total = results


st.header("Claims Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Claims", len(cleaned_df))
col2.metric("Approved Claims", len(approved))
col3.metric("Review Claims", len(review))

col4, col5 = st.columns(2)
col4.metric("Approved Amount", f"₹{approved_total:,.0f}")
col5.metric("Denied Amount", f"₹{denied_total:,.0f}")

st.subheader("Claims Records")
st.dataframe(cleaned_df, use_container_width=True)



st.header("📄 Healthcare Claim Document Upload")

st.write(
    "Upload supporting healthcare claim documents "
    "for document extraction and verification."
)

uploaded_files = st.file_uploader(
    "Upload claim documents (PDF only)",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    st.subheader("Uploaded Document Results")

    for uploaded_file in uploaded_files:

        try:
            pdf_reader = PdfReader(uploaded_file)

            extracted_text = ""

            for page in pdf_reader.pages:
                extracted_text += page.extract_text() or ""

            st.write("Document:", uploaded_file.name)

            if extracted_text.strip():

                st.success("Document text extracted successfully.")

                with st.expander("View extracted text"):
                    st.text(extracted_text)

            else:
                st.warning(
                    "No readable text found. "
                    "This PDF may be scanned or image-based."
                )

        except Exception as e:
            st.error(
                f"Could not read {uploaded_file.name}: {e}"
            )
  
# AI-Powered Document Verification

if uploaded_files and st.button("Verify Documents with AI"):

    all_document_text = ""

    for uploaded_file in uploaded_files:
        pdf_reader = PdfReader(uploaded_file)

        for page in pdf_reader.pages:
            all_document_text += page.extract_text() or ""

    if not all_document_text.strip():
        st.warning("No readable text found in the uploaded PDFs.")

    else:
        prompt = f"""
        You are a healthcare claims document assistant.

        The healthcare policy mentions these document examples:
        1. Itemized Bill
        2. Medical Report
        3. Proof of Service

        Review the uploaded document text.

        Identify which of these document types are present.
        Identify which of these document types are not found.

        Do not assume a document exists unless the text supports it.
        Do not make claim approval or denial decisions.

        Uploaded document text:
        {all_document_text}

        Give your answer in this format:

        Documents identified:
        Missing document types:
        Recommendation: Manual review if required information is missing.
        """

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            st.subheader("AI Document Verification")
            st.write(response.text)

        except Exception as e:
            st.error(f"Document verification failed: {e}")


def ask_healthcare_assistant(question):

    question_embedding = model.encode([question])

    scores = cosine_similarity(question_embedding, embeddings)

    top_indices = np.argsort(scores[0])[-3:][::-1]

    context = "\n\n".join([chunks[i] for i in top_indices])

    prompt = f"""
    You are a healthcare claims policy assistant.
    Answer using only the provided policy.
    Do not invent information.

    Policy:
    {context}

    Question:
    {question}

    Give one clear and concise answer.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


st.header("Healthcare Policy Assistant")

question = st.text_input("Ask a healthcare policy question")

if st.button("Get Answer"):
    if question:
        with st.spinner("Finding policy information..."):
            answer = ask_healthcare_assistant(question)

        st.success(answer)
    else:
        st.warning("Please enter a question.")
