import logging
import requests
import pandas as pd
from google.cloud import bigquery
from extract import fetch_products, fetch_carts, fetch_users
from transform import transform_products, transform_carts, transform_users
from datetime import datetime

# setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("pipeline.log"),
        logging.StreamHandler()
    ]
)

def load_to_bq(client, df, table_name):
    try:
        table_id = f"ecommerce-pipeline-500408.ecommerce_data.{table_name}"
        job_config = bigquery.LoadJobConfig(
            write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
            autodetect=True
        )
        job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
        job.result()
        logging.info(f"{table_name} loaded successfully! {len(df)} rows")
    except Exception as e:
        logging.error(f"Failed to load {table_name}: {str(e)}")
        raise

def run_pipeline():
    logging.info("Pipeline started!")
    try:
        # Extract
        logging.info("Extracting data from API...")
        products_df = transform_products(fetch_products())
        logging.info(f"Products extracted: {len(products_df)} rows")

        carts_df = transform_carts(fetch_carts())
        logging.info(f"Carts extracted: {len(carts_df)} rows")

        users_df = transform_users(fetch_users())
        logging.info(f"Users extracted: {len(users_df)} rows")

        # Load to BigQuery
        logging.info("Loading data to BigQuery...")
        client = bigquery.Client(project="ecommerce-pipeline-500408")
        load_to_bq(client, products_df, "products")
        load_to_bq(client, carts_df, "carts")
        load_to_bq(client, users_df, "users")

        logging.info("Pipeline completed successfully!")

    except requests.exceptions.ConnectionError:
        logging.error("API connection failed! Check internet connection.")
    except Exception as e:
        logging.error(f"Pipeline failed: {str(e)}")

if __name__ == "__main__":
    run_pipeline()
