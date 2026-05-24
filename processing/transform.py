import pandas as pd

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["transaction_amount"] = pd.to_numeric(df["transaction_amount"], errors="coerce")
    df["transaction_time"] = pd.to_datetime(df["transaction_time"], errors="coerce")

    df["is_high_value"] = df["transaction_amount"] > 10000
    df["is_missing_amount"] = df["transaction_amount"].isna()

    print("Transformation complete")
    return df