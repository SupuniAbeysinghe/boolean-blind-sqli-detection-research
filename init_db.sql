-- SQL script to create tables and sample data.
-- Note: The database 'phonestore' is already created by MySQL container via MYSQL_DATABASE env var.
-- This script will be executed automatically by MySQL on first container start.

USE phonestore;

-- Drop existing tables if they exist (for repeatable setup)
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS products;

-- Users table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);

-- Products table
CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    description TEXT
);

-- Sample users (for login and SQL injection testing)
INSERT INTO users (username, password) VALUES
('admin', 'admin123'),
('john', 'password123'),
('jane', 'test123'),
('bob', 'secret456'),
('alice', 'mypass789'),
('charlie', 'pass1234'),
('diana', 'secure123'),
('eve', 'testpass'),
('frank', 'password1'),
('grace', 'admin456'),
('henry', 'user123');

-- 10 sample phone products
INSERT INTO products (name, price, description) VALUES
('iPhone 15 Pro', 999.99, 'Apple flagship phone with A17 chip and advanced camera system.'),
('Samsung Galaxy S24 Ultra', 1099.99, 'High-end Android phone with powerful processor and S-Pen support.'),
('Google Pixel 8 Pro', 899.99, 'Google''s flagship with excellent camera and clean Android experience.'),
('OnePlus 12', 749.99, 'Fast and smooth performance with OxygenOS and high refresh-rate display.'),
('Xiaomi 14', 699.99, 'Feature-packed phone with great value for money and strong battery life.'),
('Sony Xperia 5 V', 849.99, 'Compact flagship with excellent display and camera for creators.'),
('Huawei P60 Pro', 899.99, 'Premium design with strong camera system and long battery life.'),
('Nothing Phone (2)', 649.99, 'Unique transparent design with Glyph interface and smooth Android.'),
('Motorola Edge 40', 599.99, 'Curved OLED display and fast charging at an affordable price.'),
('Nokia X30', 499.99, 'Durable phone with clean software and solid everyday performance.');


