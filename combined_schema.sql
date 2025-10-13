-- Mock data for users table
CREATE TABLE users (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL
);

INSERT INTO users (id, name, email) VALUES
(1, 'Alice Johnson', 'alice@example.com'),
(2, 'Bob Smith', 'bob@example.com'),
(3, 'Carol Davis', 'carol@example.com');-- Mock data for orders table
CREATE TABLE orders (
    id INT PRIMARY KEY,
    user_id INT NOT NULL,
    product_name VARCHAR(255) NOT NULL,
    quantity INT NOT NULL,
    order_date DATE NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

INSERT INTO orders (id, user_id, product_name, quantity, order_date) VALUES
(101, 1, 'Laptop', 1, '2023-10-01'),
(102, 2, 'Desk Chair', 2, '2023-10-02'),
(103, 1, 'Mouse', 1, '2023-10-03'),
(104, 3, 'Monitor', 1, '2023-10-04');