
import pandas as pd

def clean_claims_data(df):

    df = df.drop_duplicates().copy()

    df["claim_status"] = df["claim_status"].fillna("Unknown")

    df["claim_amount_missing"] = df["claim_amount"].isnull()

    df["invalid_amount"] = df["claim_amount"] < 0

    return df
