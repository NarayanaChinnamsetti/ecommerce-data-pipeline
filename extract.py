import requests
import pandas as pd
from datetime import datetime

BASE_URL = "https://fakestoreapi.com"

def fetch_products():
    response = requests.get(f"{BASE_URL}/products")
    response.raise_for_status()
    data = response.json()
    df = pd.DataFrame(data)
    df['rating_rate'] = df['rating'].apply(lambda x: x['rate'])
    df['rating_count'] = df['rating'].apply(lambda x: x['count'])
    df.drop(columns=['rating'], inplace=True)
    df['extracted_at'] = datetime.utcnow().isoformat()
    return df

def fetch_carts():
    response = requests.get(f"{BASE_URL}/carts")
    response.raise_for_status()
    data = response.json()
    df = pd.DataFrame(data)
    df['extracted_at'] = datetime.utcnow().isoformat()
    return df

def fetch_users():
    response = requests.get(f"{BASE_URL}/users")
    response.raise_for_status()
    data = response.json()
    df = pd.DataFrame(data)
    df['extracted_at'] = datetime.utcnow().isoformat()
    return df

if __name__ == "__main__":
    print("Fetching products...")
    products_df = fetch_products()
    print(f"  {len(products_df)} products fetched")
    print(products_df.head())

    print("\nFetching carts...")
    carts_df = fetch_carts()
    print(f"  {len(carts_df)} carts fetched")

    print("\nFetching users...")
    users_df = fetch_users()
    print(f"  {len(users_df)} users fetched")
