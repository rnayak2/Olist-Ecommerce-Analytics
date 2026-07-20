import keyring
import pandas as pd
import mysql.connector


conn = mysql.connector.connect (
    host="127.0.0.1",
    port=3306,
    user="root",
    password= keyring.get_password("mysql", "root"),
    database="olist_ecommerce_analytics"
)

cursor = conn.cursor()

print("Connected successfully!")


customers = pd.read_csv(
    "Data/olist_customers_dataset.csv"
)

customers_data = list(
    customers.itertuples(index=False, name=None)
)

cursor.executemany(
"""
INSERT INTO customers
(
customer_id,
customer_unique_id,
customer_zip_code_prefix,
customer_city,
customer_state
)
VALUES (%s,%s,%s,%s,%s)
""",
customers_data
)

conn.commit()

print(f"Loaded {cursor.rowcount} customers")

products = pd.read_csv(
    "Data/olist_products_dataset.csv"
)

products_data = list(
    products.itertuples(index=False, name=None)
)

cursor.executemany(
"""
INSERT INTO products
(
product_id,
product_category_name,
product_name_length,
product_description_length,
product_photos_qty,
product_weight_g,
product_length_cm,
product_height_cm,
product_width_cm
)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
""",
products_data
)

conn.commit()

print(f"Loaded {cursor.rowcount} products")


sellers = pd.read_csv(
    "Data/olist_sellers_dataset.csv"
)

sellers_data = list(
    sellers.itertuples(index=False, name=None)
)

cursor.executemany(
"""
INSERT INTO sellers
(
seller_id,
seller_zip_code_prefix,
seller_city,
seller_state
)
VALUES (%s,%s,%s,%s)
""",
sellers_data
)

conn.commit()

print(f"Loaded {cursor.rowcount} sellers")

orders = pd.read_csv(
    "Data/olist_orders_dataset.csv"
)

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(
        orders[col],
        errors="coerce"
    )

# Convert NaT to None for MySQL
orders = orders.astype(object).where(
    pd.notnull(orders),
    None
)

orders_data = list(
    orders.itertuples(index=False, name=None)
)

cursor.executemany(
"""
INSERT INTO orders
(
order_id,
customer_id,
order_status,
order_purchase_timestamp,
order_approved_at,
order_delivered_carrier_date,
order_delivered_customer_date,
order_estimated_delivery_date
)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
""",
orders_data
)

conn.commit()

print(f"Loaded {cursor.rowcount} orders")

order_items = pd.read_csv(
    "Data/olist_order_items_dataset.csv"
)

order_items["shipping_limit_date"] = pd.to_datetime(
    order_items["shipping_limit_date"],
    errors="coerce"
)

order_items = order_items.astype(object).where(
    pd.notnull(order_items),
    None
)

order_items_data = list(
    order_items.itertuples(index=False, name=None)
)

cursor.executemany(
"""
INSERT INTO order_items
(
order_id,
order_item_id,
product_id,
seller_id,
shipping_limit_date,
price,
freight_value
)
VALUES (%s,%s,%s,%s,%s,%s,%s)
""",
order_items_data
)

conn.commit()

print(f"Loaded {cursor.rowcount} order items")


payments = pd.read_csv(
    "Data/olist_order_payments_dataset.csv"
)

payments_data = list(
    payments.itertuples(index=False, name=None)
)

cursor.executemany(
"""
INSERT INTO order_payments
(
order_id,
payment_sequential,
payment_type,
payment_installments,
payment_value
)
VALUES (%s,%s,%s,%s,%s)
""",
payments_data
)

conn.commit()


cursor.execute("SELECT COUNT(*) FROM order_payments")
print("Payments in Python check:", cursor.fetchone())

print(f"Loaded {cursor.rowcount} payments")

reviews = pd.read_csv(
    "Data/olist_order_reviews_dataset.csv"
)

reviews = reviews.drop_duplicates(
    subset=["review_id"]
)

date_columns = [
    "review_creation_date",
    "review_answer_timestamp"
]

for col in date_columns:
    reviews[col] = pd.to_datetime(
        reviews[col],
        errors="coerce"
    )

reviews = reviews.astype(object).where(
    pd.notnull(reviews),
    None
)

reviews_data = list(
    reviews.itertuples(index=False, name=None)
)

print("Rows:", len(reviews))
print("Duplicate review IDs:", reviews["review_id"].duplicated().sum())

cursor.executemany(
"""
INSERT INTO order_reviews
(
review_id,
order_id,
review_score,
review_comment_title,
review_comment_message,
review_creation_date,
review_answer_timestamp
)
VALUES (%s,%s,%s,%s,%s,%s,%s)
""",
reviews_data
)

conn.commit()

cursor.execute("SELECT DATABASE(), @@hostname, @@port, USER()")
print(cursor.fetchone())

cursor.execute("SHOW CREATE TABLE order_reviews")
print(cursor.fetchone()[1])

print("Committed!")


cursor.execute("SELECT DATABASE()")
print("Python database:", cursor.fetchone())

cursor.execute("SELECT COUNT(*) FROM order_reviews")
print("Python review count:", cursor.fetchone())

cursor.execute("SELECT COUNT(*) FROM order_reviews")
print("Reviews loaded:", cursor.fetchone())

conn.close()

categories = pd.read_csv(
    "Data/product_category_name_translation.csv"
)

category_data = list(
    categories.itertuples(index=False, name=None)
)

cursor.executemany(
"""
INSERT INTO product_category_translation
(
product_category_name,
product_category_name_english
)
VALUES (%s,%s)
""",
category_data
)

conn.commit()

cursor.execute(
    "SELECT COUNT(*) FROM product_category_translation"
)

print(
    "Categories loaded:",
    cursor.fetchone()
)