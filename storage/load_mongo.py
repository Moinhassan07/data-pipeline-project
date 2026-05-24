import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

def load_to_mongo(df):
    client = MongoClient(os.getenv("MONGO_URI"))
    db = client["ai_data_platform"]
    collection = db["transactions"]

    records = df.to_dict("records")
    if records:
        collection.delete_many({})
        collection.insert_many(records)

    print(f"Loaded {len(records)} records to MongoDB")