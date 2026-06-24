from google.cloud import bigquery
import pandas as pd
import ast
from extract import fetch_products, fetch_carts, fetch_users
from transform import transform_products, transform_carts, transform_users

# initialize BigQuery client
client = bigquery.Client(project="ecommerce-pipeline-500408")
dataset_id = "ecommerce_data"

def load_to_bq(df, table_name):
    table_id = f"ecommerce-pipeline-500408.{dataset_id}.{table_name}"
    job_config = bigquery.LoadJobConfig(
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
        autodetect=True
    )
    job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
    job.result()
    print(f"{table_name} loaded successfully! {len(df)} rows")

if __name__ == "__main__":
    print("Extracting data...")
    products_df = transform_products(fetch_products())
    carts_df = transform_carts(fetch_carts())
    users_df = transform_users(fetch_users())

    print("Loading to BigQuery...")
    load_to_bq(products_df, "products")
    load_to_bq(carts_df, "carts")
    load_to_bq(users_df, "users")
    print("Pipeline completed successfully!")
