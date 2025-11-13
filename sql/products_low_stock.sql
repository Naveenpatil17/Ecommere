-- Products with Low Stock
-- Shows products that need restocking (stock < 50)
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    p.price,
    p.stock_quantity,
    COALESCE(SUM(oi.quantity), 0) AS total_ordered,
    CASE 
        WHEN p.stock_quantity < 10 THEN 'Critical'
        WHEN p.stock_quantity < 30 THEN 'Low'
        WHEN p.stock_quantity < 50 THEN 'Warning'
        ELSE 'OK'
    END AS stock_status
FROM 
    products p
    LEFT JOIN order_items oi ON p.product_id = oi.product_id
WHERE 
    p.stock_quantity < 50
GROUP BY 
    p.product_id, p.product_name, p.category, p.price, p.stock_quantity
ORDER BY 
    p.stock_quantity ASC;

