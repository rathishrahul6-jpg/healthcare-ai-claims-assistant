
def process_claims(df):

    # Separate approved claims
    approved_claims = df[
        (df["claim_status"] == "Approved") &
        (df["invalid_amount"] == False) &
        (df["claim_amount_missing"] == False)
    ]

    # Separate denied claims
    denied_claims = df[
        (df["claim_status"] == "Denied") &
        (df["invalid_amount"] == False) &
        (df["claim_amount_missing"] == False)
    ]

    # Identify claims requiring review
    review_claims = df[
        (df["claim_amount_missing"] == True) |
        (df["invalid_amount"] == True) |
        (df["claim_status"] == "Unknown")
    ]

    # Calculate totals
    approved_total = approved_claims["claim_amount"].sum()
    denied_total = denied_claims["claim_amount"].sum()

    return approved_claims, denied_claims, review_claims, approved_total, denied_total
