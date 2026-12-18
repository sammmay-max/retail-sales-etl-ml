import pandas as pd
from src.etl import clean

def test_clean_removes_duplicates_and_bad_rows():
    df = pd.DataFrame({
        "order_id": [1, 1, 2, 3],
        "order_date": ["2025-01-01"] * 4,
        "city": ["pune", "pune", None, "Mumbai"],
        "category": ["Sports"] * 4,
        "quantity": [2, 2, 1, 0],
        "unit_price": [100.0, 100.0, -5.0, 50.0],
        "discount_pct": [10.0, 10.0, 0.0, 0.0],
        "customer_age": [25, 25, 30, 40],
    })
    out = clean(df)
    assert len(out) == 1                      # dup, negative price, zero qty removed
    assert out.iloc[0]["revenue"] == 180.0    # 2 * 100 * 0.9
    assert out.iloc[0]["city"] == "Pune"
