import os
import psycopg2
from psycopg2.extras import execute_values
from dotenv import load_dotenv

load_dotenv()

def load_to_postgres(df):
    conn = psycopg2.connect(
        host=os.getenv("PG_HOST"),
        database=os.getenv("PG_DB"),
        user=os.getenv("PG_USER"),
        password=os.getenv("PG_PASSWORD")
    )

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            transaction_id TEXT PRIMARY KEY,
            customer_id TEXT,
            transaction_amount FLOAT,
            transaction_type TEXT,
            transaction_time TIMESTAMP,
            source TEXT,
            is_high_value BOOLEAN,
            is_missing_amount BOOLEAN
        )
    """)

    records = [
        (
            row["transaction_id"],
            row["customer_id"],
            None if row["transaction_amount"] != row["transaction_amount"] else row["transaction_amount"],
            row["transaction_type"],
            row["transaction_time"].to_pydatetime() if row["transaction_time"] == row["transaction_time"] else None,
            row["source"],
            bool(row["is_high_value"]),
            bool(row["is_missing_amount"])
        )
        for _, row in df.iterrows()
    ]

    insert_query = """
        INSERT INTO transactions (
            transaction_id, customer_id, transaction_amount, transaction_type,
            transaction_time, source, is_high_value, is_missing_amount
        ) VALUES %s
        ON CONFLICT (transaction_id) DO NOTHING
    """

    execute_values(cursor, insert_query, records)
    conn.commit()
    cursor.close()
    conn.close()

    print("Loaded to PostgreSQL")