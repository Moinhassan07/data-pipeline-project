from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import pandas as pd

from ingestion.ingest_csv import load_csv
from processing.transform import transform_data
from quality.validate import validate_data
from storage.load_postgres import load_to_postgres
from storage.load_mongo import load_to_mongo

app = FastAPI(title="AI Data Platform API")

class Transaction(BaseModel):
    transaction_id: str
    customer_id: str
    transaction_amount: Optional[float] = None
    transaction_type: str
    transaction_time: str
    source: str

@app.get("/")
def home():
    return {"message": "AI Data Platform Anomaly Detection API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/summary")
def get_summary():
    df = load_csv("data/transactions.csv")
    df = transform_data(df)

    return {
        "total_records": len(df),
        "high_value_transactions": int(df["is_high_value"].sum()),
        "missing_amount_transactions": int(df["is_missing_amount"].sum())
    }

@app.post("/ingest")
def ingest_transaction(transaction: Transaction):
    df = pd.DataFrame([transaction.model_dump()])
    df = transform_data(df)
    df = validate_data(df)
    load_to_postgres(df)
    load_to_mongo(df)

    return {
        "status": "success",
        "message": "Transaction ingested successfully"
    }