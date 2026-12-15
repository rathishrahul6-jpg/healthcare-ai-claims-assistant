
# System Architecture

## 1. Overview

The Healthcare AI Claims Assistant is an AI-powered application designed to process healthcare claims, validate claim data, and answer questions using healthcare policy documents.

## 2. Main Components

- Streamlit: User interface.
- Python: Backend processing.
- Pandas: Claims data processing.
- Claims Processing: Data cleaning, validation and classification.
- Sentence Transformers: Text embedding generation.
- Semantic Search: Retrieves relevant policy information.
- Google Gemini: AI-powered responses and document verification.
- RAG: Retrieval-Augmented Generation for policy-based question answering.
- PDF Processing: Extracts information from uploaded documents.

## 3. Application Workflow

1. User uploads or views healthcare claim information.
2. Python processes and validates claim data.
3. The application classifies claims into Approved, Denied and Manual Review.
4. The healthcare policy document is loaded and split into smaller chunks.
5. Sentence Transformers generates embeddings for policy chunks.
6. Semantic search retrieves relevant policy information.
7. Retrieved context is passed to Google Gemini.
8. Gemini generates a policy-based response.
9. Uploaded PDFs are processed and document types are identified.
10. Missing documents are detected and verification reports are generated.
11. Results are presented through the Streamlit application.

## 4. Technology Stack

- Python
- Pandas
- Streamlit
- Google Gemini API
- Sentence Transformers
- Scikit-learn
- Retrieval-Augmented Generation (RAG)
- PDF Processing

## 5. Data Privacy

This project uses synthetic healthcare claim data for educational and demonstration purposes. It does not use real patient records.

