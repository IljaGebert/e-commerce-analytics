from pathlib import Path
from src.data.load import load_csv
from src.data.clean import (
    clean_orders,
    clean_order_items,
    clean_products,
    clean_order_reviews
)

OUTPUT_PATH = Path("data/staged")

def run_staging():
    OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

    # Load raw data
    orders = load_csv("orders.csv")
    order_items = load_csv("order_items.csv")
    order_payments = load_csv("order_payments.csv")
    customers = load_csv("customers.csv")
    products = load_csv("products.csv")
    sellers = load_csv("sellers.csv")
    geolocation = load_csv("geolocation.csv")
    order_reviews = load_csv("order_reviews.csv")

    # Apply cleaning functions
    stg_orders = clean_orders(orders)
    stg_order_items = clean_order_items(order_items)
    stg_products = clean_products(products)
    stg_order_reviews = clean_order_reviews(order_reviews)

    # Pass-through tables
    stg_order_payments = order_payments.copy()
    stg_customers = customers.copy()
    stg_sellers = sellers.copy()
    stg_geolocation = geolocation.copy()

    # Flag generation
    payments_ids = set(stg_order_payments["order_id"].dropna().unique())
    stg_orders["payment_missing_flag"] = ~stg_orders["order_id"].isin(payments_ids)

    items_ids = set(stg_order_items["order_id"].dropna().unique())
    stg_orders["no_items_flag"] = ~stg_orders["order_id"].isin(items_ids)

    stg_orders["approved_missing_flag"] = stg_orders["order_approved_at"].isna()
    stg_orders["delivered_flag"] = stg_orders["order_delivered_customer_date"].notna()
    
    # Save staged data to parquet
    stg_orders.to_parquet(OUTPUT_PATH / "stg_orders.parquet", index=False)
    stg_order_items.to_parquet(OUTPUT_PATH / "stg_order_items.parquet", index=False)
    stg_products.to_parquet(OUTPUT_PATH / "stg_products.parquet", index=False)
    stg_order_reviews.to_parquet(OUTPUT_PATH / "stg_order_reviews.parquet", index=False)
    stg_order_payments.to_parquet(OUTPUT_PATH / "stg_order_payments.parquet", index=False)
    stg_customers.to_parquet(OUTPUT_PATH / "stg_customers.parquet", index=False)
    stg_sellers.to_parquet(OUTPUT_PATH / "stg_sellers.parquet", index=False)
    stg_geolocation.to_parquet(OUTPUT_PATH / "stg_geolocation.parquet", index=False)

    print("QC summary:")
    print(f" total_orders = {len(stg_orders)}")
    print(f" orders without items = {stg_orders['no_items_flag'].sum()}")
    print(f" orders without payments = {stg_orders['payment_missing_flag'].sum()}")

if __name__ == "__main__":
    run_staging()


