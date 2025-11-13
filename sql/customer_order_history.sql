-- Customer Order History
-- Shows complete order history for all customers
SELECT 
    c.customer_id,
    c.customer_name,
    c.email,
    o.order_id,
    o.order_date,
    o.total_amount AS order_total,
    o.status AS order_status,
    COUNT(oi.order_item_id) AS items_count,
    SUM(oi.quantity) AS total_items,
    p.payment_method,
    p.status AS payment_status
FROM 
    customers c
    INNER JOIN orders o ON c.customer_id = o.customer_id
    INNER JOIN order_items oi ON o.order_id = oi.order_id
    LEFT JOIN payments p ON o.order_id = p.order_id
GROUP BY 
    c.customer_id, c.customer_name, c.email, 
    o.order_id, o.order_date, o.total_amount, o.status,
    p.payment_method, p.status
ORDER BY 
    c.customer_name, o.order_date DESC;

