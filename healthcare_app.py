
from healthcare_assistant import ask_healthcare_assistant
from data_cleaning import clean_claims_data
from claims_processing import process_claims

def run_healthcare_app(df, question, model, embeddings, chunks, client):

    # Clean claims
    cleaned_df = clean_claims_data(df)

    # Process claims
    results = process_claims(cleaned_df)

    approved, denied, review, approved_total, denied_total = results

    # Generate policy answer
    answer = ask_healthcare_assistant(
        question, model, embeddings, chunks, client
    )

    return {
        "total_claims": len(cleaned_df),
        "approved_claims": len(approved),
        "denied_claims": len(denied),
        "review_claims": len(review),
        "approved_amount": approved_total,
        "denied_amount": denied_total,
        "policy_answer": answer
    }
