from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import pandas as pd

from processing.transform import transform_data
from quality.validate import validate_data
from ingestion.ingest_csv import load_csv
from streaming.producer import send_transaction

app = FastAPI()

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

@app.get("/summary")
def get_summary():
    df = load_csv("data/transactions.csv")
    df = transform_data(df)

    summary = {
        "total_records": len(df),
        "high_value_transactions": int(df["is_high_value"].sum()),
        "missing_amount_transactions": int(df["is_missing_amount"].sum())
    }

    return summary

@app.post("/ingest")
def ingest_transaction(transaction: Transaction):
    send_transaction(transaction.model_dump())
    return {"status": "success", "message": "Transaction sent to Kafka"}