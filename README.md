# Healthcare AI Claims Assistant

An AI-powered healthcare claims processing and policy assistance application built using Python, Streamlit, Retrieval-Augmented Generation (RAG), and Google Gemini.

## Project Overview

The Healthcare AI Claims Assistant automates basic healthcare claims data validation and provides AI-powered assistance for understanding healthcare claim policies.

It also allows users to upload PDF supporting documents, identify document types using Gemini, detect potentially missing documents, and download verification reports.

**Note:** This project uses synthetic healthcare claims data and is developed for educational purposes.

## Key Features

- Healthcare claims data cleaning and duplicate removal.
- Missing and negative claim amount detection.
- Claims classification into Approved, Denied, and Manual Review categories.
- Claims dashboard with summary metrics.
- Healthcare policy document processing and text chunking.
- Semantic search using Sentence Transformers.
- RAG-based policy question answering using Google Gemini.
- PDF document upload and text extraction.
- AI-powered document identification.
- Missing document detection.
- Downloadable document verification reports.
- Automated Python tests.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Cosine similarity |
| Sentence Transformers | Text embeddings |
| Google Gemini API | AI-powered responses |
| Streamlit | Web application |
| PyPDF | PDF text extraction |

## Project Architecture

1. **Data Input:** Synthetic healthcare claims data.
2. **Data Cleaning:** Removes exact duplicate records and identifies missing or invalid amounts.
3. **Claims Processing:** Classifies claims into appropriate categories.
4. **Knowledge Base:** Reads and splits healthcare policy documents into chunks.
5. **Embedding Generation:** Converts policy chunks into numerical vectors.
6. **Semantic Retrieval:** Retrieves relevant policy information using cosine similarity.
7. **LLM Response:** Gemini generates answers using retrieved policy context.
8. **Document Verification:** Extracts PDF text and uses Gemini to identify document types.
9. **Report Generation:** Creates a downloadable verification report.
10. **Deployment:** Runs as a Streamlit web application.

## Project Structure

```text

healthcare-ai-claims-assistant/
│
├── app.py
├── main.py
├── data_cleaning.py
├── claims_processing.py
├── healthcare_app.py
├── healthcare_assistant.py
├── healthcare_claims.csv
├── healthcare_policy.txt
├── test_claims.py
├── requirements.txt
├── README.md
└── ARCHITECTURE.md

```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rathishrahul6-jpg/healthcare-ai-claims-assistant.git
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Gemini API key

Set your `GEMINI_API_KEY` environment variable, or configure it using Streamlit secrets.

For Streamlit secrets, create `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Never commit API keys or secrets to GitHub.

### 4. Run the application

```bash
streamlit run app.py
```

## Testing


## Testing

The project includes automated tests for healthcare claims data cleaning and processing.

Test scenarios include:
- Duplicate record removal.
- Approved and denied claim classification.
- Missing claim amount detection.
- Negative claim amount detection.
- Zero claim amount handling.
- Missing claim status handling.
- Approved and denied claim totals.

Run the tests:

```bash
python test_claims.py
```

Expected output:

```text
All healthcare claims tests passed!
All additional validation tests passed!
```

## Known Limitations

- Uses synthetic claims data, not real patient records.
- PDF extraction supports text-based PDFs; scanned PDFs may require OCR.
- Document identification depends on the quality of extracted text and AI responses.
- The document verification checks policy-listed document examples; it does not establish actual insurance eligibility.
- Gemini API availability and usage limits may affect responses.
- Manual review is necessary before any real-world claims decision.

## Future Enhancements

- Database integration for claims management.
- OCR support for scanned documents.
- Improved document classification and validation.
- User authentication and role-based access.
- Advanced claims analytics dashboard.
- More comprehensive automated testing.

## Disclaimer

This is an educational AI engineering project. It is not intended for real-world medical, insurance, or financial decisions. No real patient information is used.

## Author

AI Engineering Portfolio Project
