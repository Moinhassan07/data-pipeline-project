# AI Data Platform for Real-Time Anomaly Detection

A recruiter-friendly end-to-end data engineering project built with Python, FastAPI, PostgreSQL, and MongoDB. The project ingests transaction data from both CSV files and API requests, applies transformation and data quality checks, flags anomalies, and stores the processed data in SQL and NoSQL systems.

## Project Overview

This project simulates a real-world data engineering workflow for transaction monitoring and anomaly detection.

### Features
- Batch ingestion from CSV
- API-based ingestion using FastAPI
- Data transformation with pandas
- Data quality validation
- PostgreSQL storage for structured records
- MongoDB storage for document-based records
- Simple anomaly flags for high-value and missing-amount transactions
- Summary API endpoint for quick analytics

## Tech Stack

- Python 3
- FastAPI
- PostgreSQL
- MongoDB
- pandas
- psycopg2-binary
- pymongo
- python-dotenv
- uvicorn
- kafka-python

## Project Structure

```bash
ai-data-platform-anomaly-detection/
├── api/
│   └── app.py
├── data/
│   └── transactions.csv
├── ingestion/
│   └── ingest_csv.py
├── processing/
│   └── transform.py
├── quality/
│   └── validate.py
├── storage/
│   ├── load_postgres.py
│   └── load_mongo.py
├── streaming/
│   ├── producer.py
│   └── consumer.py
├── .env
├── main.py
├── requirements.txt
└── README.md
```

## Pipeline Flow

1. Load transaction data from CSV or API.
2. Transform the data into correct types.
3. Run data quality checks.
4. Flag simple anomalies.
5. Store structured data in PostgreSQL.
6. Store document records in MongoDB.
7. Expose API endpoints for ingestion and summary.

## API Endpoints

### `GET /`
Health check endpoint.

### `GET /summary`
Returns:
- total records
- high value transactions
- missing amount transactions

### `POST /ingest`
Accepts a transaction payload and sends it into the pipeline.

Example request:

```json
{
  "transaction_id": "T1011",
  "customer_id": "C010",
  "transaction_amount": 25000,
  "transaction_type": "purchase",
  "transaction_time": "2026-05-25 01:05:00",
  "source": "mobile"
}
```

## How to Run

### 1. Install dependencies
```bash
python3 -m pip install -r requirements.txt
```

### 2. Configure environment variables
Create a `.env` file:

```env
PG_HOST=localhost
PG_DB=ai_data_platform
PG_USER=data_user
PG_PASSWORD=your_password
MONGO_URI=mongodb://localhost:27017
KAFKA_BOOTSTRAP_SERVERS=localhost:29092
```

### 3. Run batch pipeline
```bash
python3 main.py
```

### 4. Run API server
```bash
python3 -m uvicorn api.app:app --reload
```

### 5. Open Swagger docs
```bash
http://127.0.0.1:8000/docs
```

## Sample Output

```bash
Loaded 10 rows from data/transactions.csv
Transformation complete
Duplicate transaction IDs: 0
Duplicate business records: 0
Missing transaction amounts: 1
[QUALITY WARNING] Data quality issues found
Loaded to PostgreSQL
Loaded 10 records to MongoDB
Pipeline complete
```

## Why This Project Matters

This project demonstrates practical data engineering skills relevant to modern AI and analytics teams:

- building modular ETL pipelines
- supporting both batch and API-driven ingestion
- working with relational and NoSQL databases
- validating and monitoring data quality
- preparing datasets for analytics and anomaly detection
- exposing data services using FastAPI
- preparing the codebase for Kafka-based streaming

## Future Improvements

- Add Kafka consumer running through Docker
- Add Spark for real-time processing
- Add Airflow for orchestration
- Add Docker Compose for one-command setup
- Add dashboarding with Grafana or Streamlit
- Add advanced anomaly detection using ML models

## Author

**Moinuddin Hassan**  
GitHub: [Moinhassan07](https://github.com/Moinhassan07)
