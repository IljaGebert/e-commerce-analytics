import pandas as pd

def clean_orders(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Convert datetime columns
    datetime_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for col in datetime_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    return df

def clean_order_items(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Convert datetime column
    df["shipping_limit_date"] = pd.to_datetime(df["shipping_limit_date"], errors="coerce")
    
    return df

def clean_products(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Fix typos in column names
    df = df.rename(columns={
        "product_name_lenght": "product_name_length",
        "product_description_lenght": "product_description_length"
    })

    return df

def clean_order_reviews(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Convert datetime columns
    datetime_cols = [
        "review_creation_date",
        "review_answer_timestamp"
    ]

    for col in datetime_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    return df