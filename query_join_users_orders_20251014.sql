-- SQL query to join Users and Orders tables
-- Assumes tables exist with the following structure:
-- Users (user_id, name, email)
-- Orders (order_id, user_id, product_name, order_date)

SELECT 
    u.user_id,
    u.name,
    u.email,
    o.order_id,
    o.product_name,
    o.order_date
FROM 
    Users u
LEFT JOIN 
    Orders o
ON 
    u.user_id = o.user_id
ORDER BY 
    u.user_id, o.order_date;