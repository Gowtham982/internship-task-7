use dc;
CREATE DATABASE sales_db;
CREATE TABLE sales (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    product TEXT,
    quantity INTEGER,
    price REAL
);

INSERT INTO sales (product, quantity, price) VALUES
('Product A', 10, 15.5),
('Product B', 5, 25.0),
('Product C', 8, 12.0),
('Product A', 7, 15.5),
('Product B', 3, 25.0),
('Product C', 10, 12.0);
