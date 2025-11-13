-- Join query to get customer orders with product details
SELECT 
    c.customer_name,
    p.product_name,
    oi.quantity,
    o.total_amount AS order_amount,
    o.order_date
FROM 
    customers c
    INNER JOIN orders o ON c.customer_id = o.customer_id
    INNER JOIN order_items oi ON o.order_id = oi.order_id
    INNER JOIN products p ON oi.product_id = p.product_id
ORDER BY 
    o.order_date DESC;

