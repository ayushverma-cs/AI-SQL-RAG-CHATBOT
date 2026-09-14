CREATE DATABASE IF NOT EXISTS company_db;
USE company_db;

CREATE TABLE departments (
  id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, location VARCHAR(100) NOT NULL
);
CREATE TABLE employees (
  id INT AUTO_INCREMENT PRIMARY KEY, first_name VARCHAR(80) NOT NULL, last_name VARCHAR(80) NOT NULL,
  email VARCHAR(150) UNIQUE NOT NULL, department_id INT, job_title VARCHAR(100) NOT NULL,
  salary DECIMAL(12,2) NOT NULL, hire_date DATE NOT NULL,
  FOREIGN KEY (department_id) REFERENCES departments(id)
);
CREATE TABLE customers (
  id INT AUTO_INCREMENT PRIMARY KEY, first_name VARCHAR(80) NOT NULL, last_name VARCHAR(80) NOT NULL,
  email VARCHAR(150) UNIQUE NOT NULL, phone VARCHAR(30), city VARCHAR(100), created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE products (
  id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(150) NOT NULL, category VARCHAR(100) NOT NULL,
  price DECIMAL(12,2) NOT NULL, stock_quantity INT NOT NULL DEFAULT 0, supplier VARCHAR(150)
);
CREATE TABLE orders (
  id INT AUTO_INCREMENT PRIMARY KEY, customer_id INT NOT NULL, employee_id INT, order_date DATE NOT NULL,
  status VARCHAR(30) NOT NULL, total_amount DECIMAL(12,2) NOT NULL,
  FOREIGN KEY (customer_id) REFERENCES customers(id), FOREIGN KEY (employee_id) REFERENCES employees(id)
);
CREATE TABLE order_items (
  id INT AUTO_INCREMENT PRIMARY KEY, order_id INT NOT NULL, product_id INT NOT NULL,
  quantity INT NOT NULL, unit_price DECIMAL(12,2) NOT NULL,
  FOREIGN KEY (order_id) REFERENCES orders(id), FOREIGN KEY (product_id) REFERENCES products(id)
);

INSERT INTO departments (name, location) VALUES ('Engineering', 'New York'), ('Sales', 'Chicago'), ('Operations', 'Austin');
INSERT INTO employees (first_name, last_name, email, department_id, job_title, salary, hire_date) VALUES
('Maya', 'Patel', 'maya@company.test', 1, 'Software Engineer', 98000, '2022-03-15'),
('Jon', 'Bell', 'jon@company.test', 2, 'Account Executive', 76000, '2021-08-02'),
('Rina', 'Cole', 'rina@company.test', 3, 'Operations Manager', 87000, '2020-11-10');
INSERT INTO customers (first_name, last_name, email, phone, city) VALUES
('Nora', 'Adams', 'nora@example.com', '555-0101', 'Boston'), ('Eli', 'Stone', 'eli@example.com', '555-0102', 'Seattle');
INSERT INTO products (name, category, price, stock_quantity, supplier) VALUES
('Analytics Suite', 'Software', 299.99, 42, 'Northstar Labs'), ('Support Plan', 'Services', 99.00, 80, 'Northstar Labs'), ('Data Connector', 'Software', 149.50, 25, 'Bridge Systems');
INSERT INTO orders (customer_id, employee_id, order_date, status, total_amount) VALUES
(1, 2, '2025-01-12', 'Completed', 398.99), (2, 2, '2025-02-03', 'Processing', 299.99);
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES (1, 1, 1, 299.99), (1, 2, 1, 99.00), (2, 1, 1, 299.99);
