
import pandas as pd

from data_cleaning import clean_claims_data
from claims_processing import process_claims


def main():

    # Read healthcare claims CSV
    df = pd.read_csv("healthcare_claims.csv")

    # Clean the data
    cleaned_df = clean_claims_data(df)

    # Process claims
    results = process_claims(cleaned_df)

    approved_claims, denied_claims, review_claims, approved_total, denied_total = results

    # Display report
    print("HEALTHCARE CLAIMS REPORT")
    print("------------------------")

    print("Total claims:", len(cleaned_df))
    print("Approved claims:", len(approved_claims))
    print("Denied claims:", len(denied_claims))
    print("Review claims:", len(review_claims))

    print("Approved amount:", approved_total)
    print("Denied amount:", denied_total)


if __name__ == "__main__":
    main()
