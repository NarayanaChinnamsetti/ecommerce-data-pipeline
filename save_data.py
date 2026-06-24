from extract import fetch_products, fetch_carts, fetch_users

# fetch data
products_df = fetch_products()
carts_df = fetch_carts()
users_df = fetch_users()

# save to CSV files
products_df.to_csv("products.csv", index=False)
carts_df.to_csv("carts.csv", index=False)
users_df.to_csv("users.csv", index=False)

print("products.csv saved!")
print("carts.csv saved!")
print("users.csv saved!")

