import requests

base_url = "http://127.0.0.1:8000"

sample_payload = {
    "transaction_id": "T2001",
    "customer_id": "C200",
    "transaction_amount": 18000,
    "transaction_type": "purchase",
    "transaction_time": "2026-05-25 01:40:00",
    "source": "web"
}

print("Health:", requests.get(f"{base_url}/health").json())
print("Summary:", requests.get(f"{base_url}/summary").json())
print("Ingest:", requests.post(f"{base_url}/ingest", json=sample_payload).json())
