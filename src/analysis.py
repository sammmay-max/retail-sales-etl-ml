"""SQL analysis on the warehouse + KPI report."""
import sqlite3
import pandas as pd

QUERIES = {
    "revenue_by_city": """
        SELECT city, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue,
               ROUND(AVG(revenue),2) AS avg_order_value
        FROM fact_sales GROUP BY city ORDER BY revenue DESC""",
    "revenue_by_category": """
        SELECT category, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue
        FROM fact_sales GROUP BY category ORDER BY revenue DESC""",
    "monthly_trend": """
        SELECT month, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue
        FROM fact_sales GROUP BY month ORDER BY month""",
    "top_discount_impact": """
        SELECT discount_pct, COUNT(*) AS orders, ROUND(AVG(revenue),2) AS avg_revenue
        FROM fact_sales GROUP BY discount_pct ORDER BY discount_pct""",
}

if __name__ == "__main__":
    with sqlite3.connect("data/sales_warehouse.db") as conn:
        for name, sql in QUERIES.items():
            out = pd.read_sql(sql, conn)
            out.to_csv(f"outputs/{name}.csv", index=False)
            print(f"\n== {name} ==\n{out.to_string(index=False)}")
