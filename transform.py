import pandas as pd
import ast

def transform_products(df):
    df = df.copy()
    df['price'] = df['price'].astype(float)
    df['rating_rate'] = df['rating_rate'].astype(float)
    df['rating_count'] = df['rating_count'].astype(int)
    df['category'] = df['category'].str.strip().str.lower()
    df['title'] = df['title'].str.strip()
    return df

def transform_carts(df):
    df = df.copy()
    df['date'] = pd.to_datetime(df['date'])
    # fix: handle both string and list types
    df['products'] = df['products'].apply(
        lambda x: ast.literal_eval(x) if isinstance(x, str) else x
    )
    df['total_items'] = df['products'].apply(lambda x: sum(p['quantity'] for p in x))
    df.drop(columns=['products'], inplace=True)
    return df

def transform_users(df):
    df = df.copy()
    df['name'] = df['name'].apply(
        lambda x: ast.literal_eval(x) if isinstance(x, str) else x
    )
    df['name'] = df['name'].apply(lambda x: f"{x['firstname']} {x['lastname']}")
    df['address'] = df['address'].apply(
        lambda x: ast.literal_eval(x) if isinstance(x, str) else x
    )
    df['city'] = df['address'].apply(lambda x: x['city'])
    df.drop(columns=['address'], inplace=True)
    return df
