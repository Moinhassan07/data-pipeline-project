import json
import os
import pandas as pd
from kafka import KafkaConsumer
from dotenv import load_dotenv

from processing.transform import transform_data
from quality.validate import validate_data
from storage.load_postgres import load_to_postgres
from storage.load_mongo import load_to_mongo

load_dotenv()

consumer = KafkaConsumer(
    "transactions",
    bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:29092"),
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="transaction-consumer-group",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

print("Kafka consumer started...")

for message in consumer:
    transaction = message.value
    print("Received from Kafka:", transaction)

    df = pd.DataFrame([transaction])
    df = transform_data(df)
    df = validate_data(df)

    load_to_postgres(df)
    load_to_mongo(df)

    print("Transaction processed from Kafka")