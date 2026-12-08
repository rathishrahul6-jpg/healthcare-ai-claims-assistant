
# Healthcare AI Claims Assistant

An AI-powered healthcare claims processing and policy assistance application built using Python, Streamlit, RAG, and Google Gemini.

## Project Features

- Healthcare claims data cleaning
- Duplicate and invalid amount detection
- Claims classification: Approved, Denied, and Review
- Claims dashboard with summary metrics
- Healthcare policy document processing
- Semantic search using Sentence Transformers
- RAG-based question answering using Google Gemini
- Error handling for temporary API failures
- Automated Python tests

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Sentence Transformers
- Google Gemini API
- Streamlit

## How to Run

1. Install dependencies:

   pip install -r requirements.txt

2. Configure your Gemini API key using the GEMINI_API_KEY environment variable.

3. Start the application:

   streamlit run app.py

## Dataset

This project uses synthetic healthcare claims data.
No real patient information is used.

## Disclaimer

This is an educational AI engineering project and is not intended for real-world medical or insurance decisions.
