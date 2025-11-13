-- Top Customers by Spending
-- Shows customers ranked by total amount spent
SELECT 
    c.customer_id,
    c.customer_name,
    c.email,
    c.city,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(o.total_amount) AS total_spent,
    AVG(o.total_amount) AS avg_order_value,
    MIN(o.order_date) AS first_order_date,
    MAX(o.order_date) AS last_order_date
FROM 
    customers c
    INNER JOIN orders o ON c.customer_id = o.customer_id
GROUP BY 
    c.customer_id, c.customer_name, c.email, c.city
ORDER BY 
    total_spent DESC
LIMIT 20;

