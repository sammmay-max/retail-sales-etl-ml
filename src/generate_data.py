"""Generate a realistic synthetic retail sales dataset (with messy rows to clean)."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
cities = ["Pune", "Mumbai", "Bengaluru", "Delhi", "Hyderabad"]
categories = {"Electronics": 15000, "Clothing": 1800, "Groceries": 450, "Furniture": 9000, "Sports": 2500}
dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")

rows = []
for i in range(5000):
    cat = rng.choice(list(categories))
    base = categories[cat]
    qty = int(rng.integers(1, 6))
    price = round(base * rng.uniform(0.7, 1.4), 2)
    discount = round(float(rng.choice([0, 5, 10, 15, 20])), 1)
    rows.append({
        "order_id": 100000 + i,
        "order_date": rng.choice(dates),
        "city": rng.choice(cities),
        "category": cat,
        "quantity": qty,
        "unit_price": price,
        "discount_pct": discount,
        "customer_age": int(rng.integers(18, 70)),
    })

df = pd.DataFrame(rows)
# Inject realistic data-quality problems for the ETL step to fix
df.loc[rng.choice(df.index, 60, replace=False), "city"] = None
df.loc[rng.choice(df.index, 40, replace=False), "unit_price"] = -999
df = pd.concat([df, df.sample(50, random_state=1)], ignore_index=True)  # duplicates
df.to_csv("data/raw_sales.csv", index=False)
print(f"raw_sales.csv written: {len(df)} rows")
