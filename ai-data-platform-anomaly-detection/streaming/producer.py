import json
import os
from kafka import KafkaProducer
from dotenv import load_dotenv

load_dotenv()

producer = KafkaProducer(
    bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:29092"),
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

def send_transaction(transaction: dict):
    producer.send("transactions", transaction)
    producer.flush()
    print("Transaction sent to Kafka")