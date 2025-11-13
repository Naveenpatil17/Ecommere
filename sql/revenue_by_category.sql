-- Revenue by Category
-- Shows total revenue grouped by product category
SELECT 
    p.category,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.subtotal) AS total_revenue,
    AVG(oi.subtotal) AS avg_order_value,
    SUM(oi.quantity) AS total_quantity_sold
FROM 
    products p
    INNER JOIN order_items oi ON p.product_id = oi.product_id
    INNER JOIN orders o ON oi.order_id = o.order_id
GROUP BY 
    p.category
ORDER BY 
    total_revenue DESC;

