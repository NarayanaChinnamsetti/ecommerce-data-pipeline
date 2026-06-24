import pandas as pd
import sqlite3

# load transformed data
products_df = pd.read_csv("transformed_products.csv")
carts_df = pd.read_csv("transformed_carts.csv")
users_df = pd.read_csv("transformed_users.csv")

# create local database
conn = sqlite3.connect("ecommerce.db")

# load data into database
products_df.to_sql("products", conn, if_exists="replace", index=False)
carts_df.to_sql("carts", conn, if_exists="replace", index=False)
users_df.to_sql("users", conn, if_exists="replace", index=False)

print("Database created!")
print("\n--- Top 5 most expensive products ---")
df1 = pd.read_sql("""
    SELECT title, price, category
    FROM products
    ORDER BY price DESC
    LIMIT 5
""", conn)
print(df1)

print("\n--- Total items sold per user ---")
df2 = pd.read_sql("""
    SELECT userId, SUM(total_items) as total_items_ordered
    FROM carts
    GROUP BY userId
    ORDER BY total_items_ordered DESC
""", conn)
print(df2)

print("\n--- Products by category ---")
df3 = pd.read_sql("""
    SELECT category, COUNT(*) as total_products,
    ROUND(AVG(price), 2) as avg_price
    FROM products
    GROUP BY category
    ORDER BY avg_price DESC
""", conn)
print(df3)

conn.close()
