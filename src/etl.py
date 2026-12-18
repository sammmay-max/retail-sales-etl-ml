"""ETL pipeline: clean raw sales data and load it into SQLite (data warehouse)."""
import sqlite3
import pandas as pd

def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates(subset="order_id").copy()
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["city"] = df["city"].fillna("Unknown").str.strip().str.title()
    df = df[df["unit_price"] > 0]                       # drop invalid prices
    df = df[df["quantity"] > 0]
    df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount_pct"] / 100)).round(2)
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df.sort_values("order_date")

def load(df: pd.DataFrame, db_path="data/sales_warehouse.db"):
    with sqlite3.connect(db_path) as conn:
        df.to_sql("fact_sales", conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} clean rows into {db_path} (table: fact_sales)")

if __name__ == "__main__":
    raw = pd.read_csv("data/raw_sales.csv")
    print(f"Raw rows: {len(raw)}")
    clean_df = clean(raw)
    clean_df.to_csv("data/clean_sales.csv", index=False)
    load(clean_df)
