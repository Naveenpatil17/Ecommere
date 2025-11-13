# E-commerce Data Engineering Project - Complete Documentation

## 📋 Project Overview

This project demonstrates a complete **Data Engineering Pipeline** using Python and SQLite. It generates synthetic e-commerce data, ingests it into a database, and performs complex SQL queries for analytics.

---

## 📊 Project Structure

```
Ecommere/
├── data/                    # CSV data files (5 files)
│   ├── customers.csv        # 100 customers
│   ├── products.csv         # 50 products
│   ├── orders.csv           # 80 orders
│   ├── order_items.csv      # 203 order items
│   └── payments.csv         # 80 payments
│
├── scripts/                 # Python automation scripts
│   ├── generate_data.py     # Generates synthetic CSV data
│   ├── ingest_sqlite.py     # Loads CSVs into SQLite database
│   ├── run_queries.py       # Executes default join query
│   ├── run_query.py         # Executes specific SQL query
│   ├── run_all_queries.py   # Executes all SQL queries
│   └── view_database.py     # Views database contents
│
├── sql/                     # SQL query files (6 queries)
│   ├── create_tables.sql    # Database schema definition
│   ├── join_query.sql       # Multi-table join query
│   ├── revenue_by_category.sql
│   ├── top_customers_by_spending.sql
│   ├── products_low_stock.sql
│   ├── monthly_sales_report.sql
│   └── customer_order_history.sql
│
├── database/                # SQLite database
│   ├── ecommerce.db         # Main database file
│   └── ecommerce_schema.sql # Exported schema (readable)
│
├── README.md                # Project documentation
├── requirements.txt         # Python dependencies
└── .gitignore              # Git ignore rules
```

---

## 🔢 Total Queries Added: **6 SQL Queries**

### Query 1: `join_query.sql` - Multi-Table Join
**Purpose:** Join customers, orders, order_items, and products to show complete order details

**Why:** This is the core query demonstrating how to combine data from multiple related tables to get a complete picture of customer purchases.

**Output Columns:**
- `customer_name` - Who made the purchase
- `product_name` - What was purchased
- `quantity` - How many items
- `order_amount` - Total order value
- `order_date` - When the order was placed

**SQL Logic:**
```sql
SELECT 
    c.customer_name,
    p.product_name,
    oi.quantity,
    o.total_amount AS order_amount,
    o.order_date
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
INNER JOIN order_items oi ON o.order_id = oi.order_id
INNER JOIN products p ON oi.product_id = p.product_id
ORDER BY o.order_date DESC;
```

---

### Query 2: `revenue_by_category.sql` - Revenue Analysis
**Purpose:** Calculate total revenue grouped by product category

**Why:** Business needs to understand which product categories generate the most revenue for strategic planning.

**Output Columns:**
- `category` - Product category name
- `total_orders` - Number of orders in this category
- `total_revenue` - Sum of all sales in this category
- `avg_order_value` - Average order value
- `total_quantity_sold` - Total items sold

**Business Value:** Helps identify best-performing categories and optimize inventory.

---

### Query 3: `top_customers_by_spending.sql` - Customer Analytics
**Purpose:** Identify top 20 customers by total spending

**Why:** Customer retention and VIP customer identification for loyalty programs.

**Output Columns:**
- `customer_id`, `customer_name`, `email`, `city`
- `total_orders` - Number of orders placed
- `total_spent` - Total amount spent
- `avg_order_value` - Average order value
- `first_order_date`, `last_order_date` - Customer activity timeline

**Business Value:** Target high-value customers for special offers and retention campaigns.

---

### Query 4: `products_low_stock.sql` - Inventory Management
**Purpose:** Alert system for products that need restocking

**Why:** Prevent stockouts and ensure product availability.

**Output Columns:**
- `product_id`, `product_name`, `category`, `price`
- `stock_quantity` - Current stock level
- `total_ordered` - Total quantity ordered historically
- `stock_status` - Alert level (Critical/Low/Warning/OK)

**Business Value:** Automated inventory alerts help maintain optimal stock levels.

---

### Query 5: `monthly_sales_report.sql` - Time Series Analysis
**Purpose:** Monthly sales performance metrics

**Why:** Track business growth and identify seasonal trends.

**Output Columns:**
- `month` - Year-month (YYYY-MM)
- `total_orders` - Orders in that month
- `unique_customers` - Number of distinct customers
- `total_revenue` - Monthly revenue
- `avg_order_value` - Average order size
- `total_items_sold` - Total products sold
- `unique_products_sold` - Product variety

**Business Value:** Monthly performance tracking and trend analysis.

---

### Query 6: `customer_order_history.sql` - Complete Order History
**Purpose:** Comprehensive view of all customer orders with payment details

**Why:** Customer service and order tracking needs.

**Output Columns:**
- `customer_id`, `customer_name`, `email`
- `order_id`, `order_date`, `order_total`, `order_status`
- `items_count` - Number of items in order
- `total_items` - Total quantity
- `payment_method`, `payment_status`

**Business Value:** Complete order visibility for customer support and analytics.

---

## 🎲 How Fake Data is Generated

### Technology Used: **Faker Library**

**Faker** is a Python library that generates realistic fake data for testing and development.

### Data Generation Process:

#### 1. **Customer Data** (`customers.csv`)
```python
from faker import Faker
fake = Faker()

# Generated fields:
- customer_id: Sequential (1-100)
- customer_name: fake.name() → "John Smith", "Sarah Johnson"
- email: fake.email() → "john.smith@example.com"
- phone: fake.phone_number() → "+1-555-123-4567"
- address: fake.street_address() → "123 Main St"
- city: fake.city() → "New York"
- country: fake.country() → "United States"
- created_at: fake.date_time_between() → Random timestamp
```

#### 2. **Product Data** (`products.csv`)
```python
# Generated fields:
- product_id: Sequential (1-50)
- product_name: fake.catch_phrase() → "Exclusive mobile infrastructure"
- category: Random from list → ["Electronics", "Clothing", "Books", ...]
- price: random.uniform(10.0, 500.0) → $10 to $500
- description: fake.text() → Random product description
- stock_quantity: random.randint(0, 500) → 0 to 500 units
- created_at: Random timestamp
```

#### 3. **Order Data** (`orders.csv`)
```python
# Generated fields:
- order_id: Sequential (1-80)
- customer_id: Random from 1-100 (links to customers)
- order_date: fake.date_time_between() → Random date in past year
- total_amount: Calculated from order_items
- status: Random → ["pending", "completed", "shipped", "cancelled"]
```

#### 4. **Order Items** (`order_items.csv`)
```python
# Generated fields:
- order_item_id: Sequential (1-203)
- order_id: Links to orders (each order has 1-4 items)
- product_id: Random from 1-50 (links to products)
- quantity: random.randint(1, 5) → 1 to 5 items
- unit_price: From product.price
- subtotal: quantity × unit_price
```

#### 5. **Payment Data** (`payments.csv`)
```python
# Generated fields:
- payment_id: Same as order_id (1 payment per order)
- order_id: Links to orders
- payment_method: Random → ["Credit Card", "Debit Card", "PayPal", ...]
- amount: Same as order.total_amount
- payment_date: order_date + random hours (0-24)
- status: Random → ["completed", "pending", "failed"]
```

---

## 🔗 How IDs are Linked (Data Relationships)

### Primary Keys (Unique Identifiers):
- `customers.customer_id` → 1, 2, 3, ..., 100
- `products.product_id` → 1, 2, 3, ..., 50
- `orders.order_id` → 1, 2, 3, ..., 80
- `order_items.order_item_id` → 1, 2, 3, ..., 203
- `payments.payment_id` → 1, 2, 3, ..., 80

### Foreign Keys (Relationships):

1. **Orders → Customers**
   ```
   orders.customer_id → customers.customer_id
   Example: Order #5 belongs to Customer #23
   ```

2. **Order Items → Orders**
   ```
   order_items.order_id → orders.order_id
   Example: Order Item #10 belongs to Order #3
   ```

3. **Order Items → Products**
   ```
   order_items.product_id → products.product_id
   Example: Order Item #10 contains Product #15
   ```

4. **Payments → Orders**
   ```
   payments.order_id → orders.order_id
   Example: Payment #5 is for Order #5
   ```

### Data Integrity:
- All foreign keys reference valid primary keys
- No orphaned records (all relationships are valid)
- Order totals match sum of order_items subtotals
- Payment amounts match order amounts

---

## 📈 Data Statistics

| Table | Rows | Description |
|-------|------|-------------|
| customers | 100 | Customer information |
| products | 50 | Product catalog |
| orders | 80 | Customer orders |
| order_items | 203 | Items in each order |
| payments | 80 | Payment transactions |
| **Total** | **513** | **Total records** |

---

## 🛠️ How to Use

### Step 1: Generate Data
```bash
python scripts/generate_data.py
```
- Creates 5 CSV files with synthetic data
- Uses Faker library for realistic data
- Ensures all IDs are properly linked

### Step 2: Ingest into Database
```bash
python scripts/ingest_sqlite.py
```
- Creates SQLite database
- Creates all tables with relationships
- Loads all CSV data

### Step 3: Run Queries
```bash
# Run default query
python scripts/run_queries.py

# Run specific query
python scripts/run_query.py revenue_by_category.sql

# Run all queries
python scripts/run_all_queries.py
```

---

## 📝 Key Features

✅ **Automatic Data Generation** - Realistic fake data using Faker  
✅ **Data Integrity** - All foreign keys properly linked  
✅ **6 SQL Queries** - Comprehensive analytics queries  
✅ **Automated Pipeline** - Scripts handle entire workflow  
✅ **Documentation** - Complete project documentation  

---

## 🎯 Project Goals Achieved

1. ✅ Generate synthetic e-commerce data (5 CSV files)
2. ✅ Ingest data into SQLite database
3. ✅ Create SQL queries joining multiple tables
4. ✅ Generate output and analytics
5. ✅ Complete documentation

---

## 📚 Technologies Used

- **Python 3.7+** - Programming language
- **Faker** - Fake data generation
- **Pandas** - Data manipulation
- **SQLite3** - Database (built into Python)
- **SQL** - Query language

---

## 🔍 Query Summary Table

| # | Query File | Purpose | Tables Joined | Output Rows |
|---|------------|---------|---------------|-------------|
| 1 | join_query.sql | Customer orders with products | 4 tables | ~203 |
| 2 | revenue_by_category.sql | Revenue by category | 3 tables | ~8 |
| 3 | top_customers_by_spending.sql | Top customers | 2 tables | 20 |
| 4 | products_low_stock.sql | Low stock alerts | 2 tables | Variable |
| 5 | monthly_sales_report.sql | Monthly sales | 2 tables | ~12 |
| 6 | customer_order_history.sql | Complete order history | 4 tables | ~203 |

---

## 📄 For Presentation

This document contains all information needed for:
- Project overview
- Query explanations
- Data generation methodology
- Technical implementation details
- Business value of each query

**Total Queries:** 6 SQL queries  
**Total Data Records:** 513 records across 5 tables  
**Data Generation:** Faker library with proper ID relationships  

---

*Generated for E-commerce Data Engineering Project*

