-- Monthly Sales Report
-- Shows sales statistics grouped by month
SELECT 
    strftime('%Y-%m', o.order_date) AS month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT o.customer_id) AS unique_customers,
    SUM(o.total_amount) AS total_revenue,
    AVG(o.total_amount) AS avg_order_value,
    SUM(oi.quantity) AS total_items_sold,
    COUNT(DISTINCT oi.product_id) AS unique_products_sold
FROM 
    orders o
    INNER JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY 
    strftime('%Y-%m', o.order_date)
ORDER BY 
    month DESC;

