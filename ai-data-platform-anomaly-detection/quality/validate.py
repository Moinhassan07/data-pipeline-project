import pandas as pd

def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    duplicate_transaction_id_count = df.duplicated(subset=["transaction_id"]).sum()
    duplicate_business_record_count = df.duplicated(
        subset=["customer_id", "transaction_amount", "transaction_time", "source"]
    ).sum()
    missing_amount_count = df["transaction_amount"].isna().sum()

    print(f"Duplicate transaction IDs: {duplicate_transaction_id_count}")
    print(f"Duplicate business records: {duplicate_business_record_count}")
    print(f"Missing transaction amounts: {missing_amount_count}")

    if (
        duplicate_transaction_id_count == 0
        and duplicate_business_record_count == 0
        and missing_amount_count == 0
    ):
        print("[QUALITY OK] All checks passed")
    else:
        print("[QUALITY WARNING] Data quality issues found")

    return df