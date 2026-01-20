from pathlib import Path
import pandas as pd
import numpy as np

# Dimension table builders
def build_dim_customers(customers: pd.DataFrame) -> pd.DataFrame:
    df = customers.copy()
    keep = [
        "customer_id", "customer_unique_id", "customer_zip_code_prefix",
        "customer_city", "customer_state"
    ]
    exist = [c for c in keep if c in df.columns]
    dim = df[exist].drop_duplicates(subset=["customer_id"]).reset_index(drop=True)
    return dim


def build_dim_products(products: pd.DataFrame) -> pd.DataFrame:
    df = products.copy()
    keep = [
        "product_id", "product_category_name", "product_name_length",
        "product_description_length", "product_photos_qty", "product_weight_g"
    ]
    exist = [c for c in keep if c in df.columns]
    dim = df[exist].drop_duplicates(subset=["product_id"]).reset_index(drop=True)
    return dim

def build_dim_sellers(sellers: pd.DataFrame) -> pd.DataFrame:
    df = sellers.copy()
    keep = [
        "seller_id", "seller_zip_code_prefix", "seller_city", "seller_state"
    ]
    exist = [c for c in keep if c in df.columns]
    dim = df[exist].drop_duplicates(subset=["seller_id"]).reset_index(drop=True)
    return dim

def build_fact_order_items(stg_orders, stg_order_items, stg_products, stg_sellers):
    oi = stg_order_items.copy()

    oi["price"] = pd.to_numeric(oi["price"], errors="coerce")
    oi["freight_value"] = pd.to_numeric(oi["freight_value"], errors="coerce")

    # join product and seller info
    oi = oi.merge(stg_products[["product_id", "product_category_name"]], on="product_id", how="left")
    oi = oi.merge(stg_sellers[["seller_id", "seller_state"]], on="seller_id", how="left")

    oi["item_revenue"] = oi["price"].fillna(0)
    oi["item_freight"] = oi["freight_value"].fillna(0)

    cols = ["order_id", "order_item_id", "product_id", "seller_id", "price", "freight_value", "item_revenue", 
            "item_freight", "product_category_name", "seller_state"]
    fact = oi[cols].drop_duplicates().reset_index(drop=True)
    return fact

def build_fact_orders_agg(stg_orders, stg_order_items, stg_order_payments, stg_order_reviews):
    ords = stg_orders.copy()

    # aggregate items
    items_agg = stg_order_items.groupby("order_id").agg(
        n_items=("order_item_id","count"),
        gmv=("price","sum")
    ).reset_index()

    # aggregate payments
    pay_agg = stg_order_payments.groupby("order_id").agg(
        payment_sum=("payment_value","sum"),
        n_payments=("payment_value","count")
    ).reset_index()

    # aggregate reviews
    rev_agg = stg_order_reviews.groupby("order_id").agg(
        avg_review_score=("review_score","mean")
    ).reset_index()

    # merge all aggregates with orders
    df = ords.merge(items_agg, on="order_id", how="left") \
             .merge(pay_agg, on="order_id", how="left") \
             .merge(rev_agg, on="order_id", how="left")

    # fill values & calculated fields
    df["n_items"] = df["n_items"].fillna(0).astype(int)
    df["gmv"] = df["gmv"].fillna(0.0)
    df["payment_sum"] = df["payment_sum"].fillna(0.0)
    df["delivery_days"] = (df["order_delivered_customer_date"] - df["order_purchase_timestamp"]).dt.days

    # flags from staging
    flags = [f for f in ["payment_missing_flag","no_items_flag","approved_missing_flag","delivered_flag"] if f in df.columns]

    cols_keep = ["order_id","customer_id","order_purchase_timestamp","order_status","n_items","gmv","payment_sum","delivery_days", 
                 "avg_review_score", "n_payments"] + flags
    exist = [c for c in cols_keep if c in df.columns]
    df = df[exist]
    return df

import sqlite3

def save_model_to_sqlite(dim_customers, dim_products, dim_sellers, fact_order_items, fact_orders_agg, db_path= "data/warehouse/olist.db"):
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)

    dim_customers.to_sql("dim_customers", conn, if_exists="replace", index=False)
    dim_products.to_sql("dim_products", conn, if_exists="replace", index=False)
    dim_sellers.to_sql("dim_sellers", conn, if_exists="replace", index=False)
    fact_order_items.to_sql("fact_order_items", conn, if_exists="replace", index=False)
    fact_orders_agg.to_sql("fact_orders_agg", conn, if_exists="replace", index=False)

    conn.close()
    print(f"All modeled tables saved to SQLite at {db_path}")

if __name__ == "__main__":
    from src.data.load import load_parquet
    
    # Load staged data
    stg_orders = load_parquet("data/staged/stg_orders.parquet")
    stg_order_items = load_parquet("data/staged/stg_order_items.parquet")
    stg_products = load_parquet("data/staged/stg_products.parquet")
    stg_sellers = load_parquet("data/staged/stg_sellers.parquet")
    stg_order_payments = load_parquet("data/staged/stg_order_payments.parquet")
    stg_order_reviews = load_parquet("data/staged/stg_order_reviews.parquet")
    stg_customers = load_parquet("data/staged/stg_customers.parquet")

    # Build dimension tables
    dim_cust = build_dim_customers(stg_customers)
    dim_prod = build_dim_products(stg_products)
    dim_seller = build_dim_sellers(stg_sellers)
    fact_oi = build_fact_order_items(stg_orders, stg_order_items, stg_products, stg_sellers)
    fact_orders = build_fact_orders_agg(stg_orders, stg_order_items, stg_order_payments, stg_order_reviews)

    # Save to SQLite
    save_model_to_sqlite(dim_cust, dim_prod, dim_seller, fact_oi, fact_orders)