-- Row count and sample data
SELECT count(*) AS product_count FROM products;
SELECT id, name, price, stock FROM products ORDER BY id;

-- Duplicate primary key check (should fail when repeated)
-- INSERT INTO products (id, name, price, stock) VALUES (1, 'Duplicate', 10, 1);

-- Constraint checks (each statement should fail)
-- INSERT INTO products (name, price, stock) VALUES ('Bad price', 0, 1);
-- INSERT INTO products (name, price, stock) VALUES ('Bad stock', 10, -1);
-- INSERT INTO products (name, price, stock) VALUES ('   ', 10, 1);
