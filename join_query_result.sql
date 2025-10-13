SELECT users.name, users.email, orders.product_name, orders.quantity, orders.order_date FROM users JOIN orders ON users.id = orders.user_id;
