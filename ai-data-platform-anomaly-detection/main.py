from ingestion.ingest_csv import load_csv
from processing.transform import transform_data
from quality.validate import validate_data
from storage.load_postgres import load_to_postgres
from storage.load_mongo import load_to_mongo

def run_pipeline():
    file_path = "data/transactions.csv"

    df = load_csv(file_path)
    df = transform_data(df)
    df = validate_data(df)

    load_to_postgres(df)
    load_to_mongo(df)

    print("Pipeline complete")

if __name__ == "__main__":
    run_pipeline()