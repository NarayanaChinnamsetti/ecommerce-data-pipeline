import pandas as pd
import ast
from transform import transform_products, transform_carts, transform_users

products_df = pd.read_csv("products.csv")
carts_df = pd.read_csv("carts.csv")
users_df = pd.read_csv("users.csv")

products_df = transform_products(products_df)
carts_df = transform_carts(carts_df)
users_df = transform_users(users_df)

products_df.to_csv("transformed_products.csv", index=False)
carts_df.to_csv("transformed_carts.csv", index=False)
users_df.to_csv("transformed_users.csv", index=False)

print("transformed_products.csv saved!")
print("transformed_carts.csv saved!")
print("transformed_users.csv saved!")
