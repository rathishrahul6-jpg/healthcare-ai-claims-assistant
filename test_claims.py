
import pandas as pd

from data_cleaning import clean_claims_data
from claims_processing import process_claims


# Create test dataset
data = {
    "claim_id": ["CLM1001", "CLM1002", "CLM1003", "CLM1004", "CLM1001"],
    "patient_name": ["John", "David", "Sarah", "Michael", "John"],
    "claim_amount": [5000, 8000, None, -12000, 5000],
    "claim_status": ["Approved", "Denied", "Approved", "Denied", "Approved"]
}

df = pd.DataFrame(data)

# Clean the data
cleaned_df = clean_claims_data(df)

# Process the claims
results = process_claims(cleaned_df)

approved_claims, denied_claims, review_claims, approved_total, denied_total = results

# Automated tests
assert len(cleaned_df) == 4
assert len(approved_claims) == 1
assert len(denied_claims) == 1
assert len(review_claims) == 2
assert approved_total == 5000
assert denied_total == 8000

print("All healthcare claims tests passed!")


# Additional validation tests
additional_data = {
    "claim_id": ["CLM1005", "CLM1006"],
    "patient_name": ["Alex", "Priya"],
    "claim_amount": [0, 1000],
    "claim_status": ["Approved", None]
}

additional_df = pd.DataFrame(additional_data)

additional_cleaned = clean_claims_data(additional_df)

additional_results = process_claims(additional_cleaned)

additional_approved, additional_denied, additional_review, additional_approved_total, additional_denied_total = additional_results

# Test zero amount
assert len(additional_approved) == 1
assert additional_approved_total == 0

# Test missing claim status
assert len(additional_review) == 1

print("All additional validation tests passed!")
