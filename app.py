import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# import os
# print("Path:",os.path.isfile('data/olist_customers_dataset.csv'))


df_customer = pd.read_csv((r'C:\Users\yuvam\Desktop\olist_customers_dataset.csv'))

print(df_customer.head(10))
df_customer.info()
df_customer.describe()

df_customer['customer_zip_code_prefix'] = (
    df_customer['customer_zip_code_prefix']
    .fillna(0)                # handle missing values first
    .astype(str)              # convert to string
    .str.zfill(5)             # pad with leading zeros
)
print(df_customer['customer_zip_code_prefix'].sample(20))

df_customer['customer_city'] = df_customer['customer_city'].str.title().str.strip()
print(df_customer['customer_city'])

print(df_customer.duplicated().sum())
print(df_customer['customer_unique_id'].duplicated().sum())
df_customer.isnull().sum()

df_customer['customer_city'].value_counts().head(10)

df_order = pd.read_csv((r'C:\Users\yuvam\Desktop\olist_orders_dataset.csv'))
print(df_order.head(10))
df_order.info()
df_order.describe()
date_cols = [
    'order_purchase_timestamp', 
    'order_approved_at', 
    'order_delivered_carrier_date', 
    'order_delivered_customer_date', 
    'order_estimated_delivery_date'
]

for col in date_cols:
    df_order[col] = pd.to_datetime(df_order[col], errors='coerce')

df_order.info()
df_order.isnull().sum()
df_order.duplicated().sum()
df_order['order_id'].nunique()

df_order.duplicated().sum()
df_order['order_id'].nunique()

df_order_items = pd.read_csv((r'C:\Users\yuvam\Desktop\olist_order_items_dataset.csv'))
df_order_items.head(10)
df_order_items.info()

df_order_items.info()
df_order_items['shipping_limit_date'] = pd.to_datetime(df_order_items['shipping_limit_date'], errors='coerce')
df_order_items.info()

df_products = pd.read_csv((r'C:\Users\yuvam\Desktop\olist_products_dataset.csv'))
df_products.info()

df_products['product_category_name'] = df_products['product_category_name'].str.title()
df_products['product_category_name'] = df_products['product_category_name'].fillna('Unknown')
print(df_products)
df_products.info()

orders_full = pd.merge(
    df_order, 
    df_order_items, 
    on='order_id',   # the common key
    how='inner'      # only keep orders that have items
)
print(orders_full.head())
print(orders_full.columns)

print(orders_full.isnull().sum())

order_product = pd.merge(
    orders_full, 
    df_products, 
    on='product_id',   # the common key
    how='inner'      # only keep orders that have items
)
print(order_product.head())
print(order_product.columns)

print(order_product.isnull().sum())

order_product['profit'] = order_product['price'] - order_product['freight_value']
print(order_product)

order_product['total_profit']=order_product.groupby('product_category_name')['profit'].transform('sum')
print(order_product['total_profit'])


