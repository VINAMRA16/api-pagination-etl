import config
from extract import fetch_customer_data
from transform import clean_customer_data
from load import load_to_db


def run_pipeline():

    print("IGNITION: Starting ETL Pipeline\n")

    raw_data = fetch_customer_data()
    clean_df = clean_customer_data(raw_data)
    load_to_db(clean_df)

    print("SUCCESS: Pipeline Complete")

if __name__ == "__main__":
    run_pipeline()