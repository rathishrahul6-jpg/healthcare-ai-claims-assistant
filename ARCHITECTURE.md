
# System Architecture

## 1. Overview

The Healthcare AI Claims Assistant is an AI-powered application designed to process healthcare claims and answer questions using healthcare policy documents.

## 2. Main Components

- Streamlit: User interface.
- Python: Backend processing.
- Claims Processing: Data cleaning, validation and classification.
- Google Gemini: AI-powered responses and document verification.
- RAG: Retrieval-Augmented Generation for policy-based question answering.
- PDF Processing: Extracts information from uploaded documents.

## 3. Application Workflow

1. User uploads or views healthcare claim information.
2. Python processes and validates claim data.
3. The application classifies claims.
4. The RAG pipeline retrieves relevant policy information.
5. Google Gemini generates responses using retrieved context.
6. Uploaded PDFs are processed and verified.
7. Results and downloadable reports are presented to the user.

## 4. Technology Stack

- Python
- Streamlit
- Google Gemini
- Retrieval-Augmented Generation (RAG)
- PDF Processing
- Pandas

## 5. Data Privacy

This project uses synthetic healthcare claim data for educational and demonstration purposes.
