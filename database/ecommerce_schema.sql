-- E-commerce Database Schema
-- Generated from: ecommerce.db
-- ======================================================================

-- Table: customers
-- ----------------------------------------------------------------------
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT,
    address TEXT,
    city TEXT,
    country TEXT,
    created_at TEXT
)

-- Total rows: 100

-- Columns:
--   customer_id (INTEGER PRIMARY KEY)
--   customer_name (TEXT NOT NULL)
--   email (TEXT NOT NULL)
--   phone (TEXT)
--   address (TEXT)
--   city (TEXT)
--   country (TEXT)
--   created_at (TEXT)


-- Table: order_items
-- ----------------------------------------------------------------------
CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    subtotal REAL NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)

-- Total rows: 203

-- Columns:
--   order_item_id (INTEGER PRIMARY KEY)
--   order_id (INTEGER NOT NULL)
--   product_id (INTEGER NOT NULL)
--   quantity (INTEGER NOT NULL)
--   unit_price (REAL NOT NULL)
--   subtotal (REAL NOT NULL)


-- Table: orders
-- ----------------------------------------------------------------------
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    total_amount REAL NOT NULL,
    status TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)

-- Total rows: 80

-- Columns:
--   order_id (INTEGER PRIMARY KEY)
--   customer_id (INTEGER NOT NULL)
--   order_date (TEXT NOT NULL)
--   total_amount (REAL NOT NULL)
--   status (TEXT)


-- Table: payments
-- ----------------------------------------------------------------------
CREATE TABLE payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    payment_method TEXT NOT NULL,
    amount REAL NOT NULL,
    payment_date TEXT NOT NULL,
    status TEXT,
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
)

-- Total rows: 80

-- Columns:
--   payment_id (INTEGER PRIMARY KEY)
--   order_id (INTEGER NOT NULL)
--   payment_method (TEXT NOT NULL)
--   amount (REAL NOT NULL)
--   payment_date (TEXT NOT NULL)
--   status (TEXT)


-- Table: products
-- ----------------------------------------------------------------------
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    price REAL NOT NULL,
    description TEXT,
    stock_quantity INTEGER,
    created_at TEXT
)

-- Total rows: 50

-- Columns:
--   product_id (INTEGER PRIMARY KEY)
--   product_name (TEXT NOT NULL)
--   category (TEXT)
--   price (REAL NOT NULL)
--   description (TEXT)
--   stock_quantity (INTEGER)
--   created_at (TEXT)

