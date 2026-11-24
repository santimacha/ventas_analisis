CREATE DATABASE IF NOT EXISTS ventas_db;
USE ventas_db;

DROP TABLE IF EXISTS orders;
CREATE TABLE orders (
    order_id      VARCHAR(30) PRIMARY KEY,
    order_date    DATE NOT NULL,
    ship_date     DATE NOT NULL,
    ship_mode     VARCHAR(30),
    customer_id   VARCHAR(30),
    customer_name VARCHAR(100),
    segment       VARCHAR(30),
    region        VARCHAR(30),
    state         VARCHAR(50),
    city          VARCHAR(60),
    category      VARCHAR(40),
    sub_category  VARCHAR(40),
    product_name  VARCHAR(120),
    quantity      INT,
    unit_price    DECIMAL(12,2),
    discount      DECIMAL(4,2),
    sales         DECIMAL(12,2),
    cost          DECIMAL(12,2),
    profit        DECIMAL(12,2),
    INDEX idx_date (order_date),
    INDEX idx_customer (customer_id),
    INDEX idx_category (category)
);
