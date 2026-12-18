-- KPI queries used in src/analysis.py
SELECT city, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue
FROM fact_sales GROUP BY city ORDER BY revenue DESC;

SELECT month, ROUND(SUM(revenue),2) AS revenue
FROM fact_sales GROUP BY month ORDER BY month;

-- Customers who spent more than the average order value
SELECT order_id, city, category, revenue
FROM fact_sales
WHERE revenue > (SELECT AVG(revenue) FROM fact_sales)
ORDER BY revenue DESC LIMIT 10;
