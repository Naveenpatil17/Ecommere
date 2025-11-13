# E-commerce Data Engineering Project

A complete data engineering exercise that demonstrates generating synthetic e-commerce data, ingesting it into SQLite, and running complex SQL queries.

## 📁 Project Structure

```
Ecommere/
├── data/                  # CSV data files
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── payments.csv
├── scripts/              # Python scripts
│   ├── __init__.py
│   ├── generate_data.py  # Generate synthetic CSV data
│   ├── ingest_sqlite.py  # Load CSVs into SQLite
│   ├── run_queries.py    # Execute default join query
│   ├── run_query.py      # Execute a specific SQL query
│   └── run_all_queries.py # Execute all SQL queries
├── sql/                  # SQL scripts
│   ├── __init__.py
│   ├── create_tables.sql # Database schema
│   ├── join_query.sql    # Join query example
│   ├── revenue_by_category.sql
│   ├── top_customers_by_spending.sql
│   ├── products_low_stock.sql
│   ├── monthly_sales_report.sql
│   └── customer_order_history.sql
├── database/             # SQLite database
│   └── ecommerce.db      # Generated database file
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install faker pandas
```

Note: `sqlite3` is included in Python's standard library, so no installation needed.

### 2. Generate Synthetic Data

Generate CSV files with synthetic e-commerce data:

```bash
python scripts/generate_data.py
```

This will create:
- `customers.csv` (100 rows)
- `products.csv` (50 rows)
- `orders.csv` (80 rows)
- `order_items.csv` (~150 rows)
- `payments.csv` (80 rows)

All files are saved in the `data/` directory.

### 3. Ingest Data into SQLite

Load all CSV files into a SQLite database:

```bash
python scripts/ingest_sqlite.py
```

This will:
- Create `database/ecommerce.db`
- Create all necessary tables
- Load all CSV data into the database
- Display a summary of rows inserted

### 4. Run SQL Queries

**Option A: Run the default join query:**
```bash
python scripts/run_queries.py
```

**Option B: Run a specific query:**
```bash
python scripts/run_query.py revenue_by_category.sql
python scripts/run_query.py top_customers_by_spending.sql
python scripts/run_query.py products_low_stock.sql
python scripts/run_query.py monthly_sales_report.sql
python scripts/run_query.py customer_order_history.sql
```

**Option C: Run all queries at once:**
```bash
python scripts/run_all_queries.py
```

All scripts will:
- Connect to the SQLite database
- Execute the SQL query/queries
- Display results in a formatted table
- Show summary statistics

## 📊 Database Schema

### Tables

1. **customers** - Customer information
   - customer_id, customer_name, email, phone, address, city, country, created_at

2. **products** - Product catalog
   - product_id, product_name, category, price, description, stock_quantity, created_at

3. **orders** - Customer orders
   - order_id, customer_id, order_date, total_amount, status

4. **order_items** - Items in each order
   - order_item_id, order_id, product_id, quantity, unit_price, subtotal

5. **payments** - Payment transactions
   - payment_id, order_id, payment_method, amount, payment_date, status

### Relationships

- `orders.customer_id` → `customers.customer_id`
- `order_items.order_id` → `orders.order_id`
- `order_items.product_id` → `products.product_id`
- `payments.order_id` → `orders.order_id`

## 📝 Available SQL Queries

### 1. `join_query.sql` - Customer Orders with Products
Joins all tables to show:
- Customer name
- Product name
- Quantity ordered
- Order amount
- Order date

Results are ordered by order date (most recent first).

### 2. `revenue_by_category.sql` - Revenue by Category
Shows total revenue grouped by product category:
- Category name
- Total orders
- Total revenue
- Average order value
- Total quantity sold

### 3. `top_customers_by_spending.sql` - Top Customers
Shows top 20 customers ranked by total spending:
- Customer details
- Total orders
- Total amount spent
- Average order value
- First and last order dates

### 4. `products_low_stock.sql` - Low Stock Alert
Shows products that need restocking (stock < 50):
- Product details
- Current stock quantity
- Total ordered
- Stock status (Critical/Low/Warning/OK)

### 5. `monthly_sales_report.sql` - Monthly Sales
Shows sales statistics grouped by month:
- Month
- Total orders
- Unique customers
- Total revenue
- Average order value
- Items sold

### 6. `customer_order_history.sql` - Complete Order History
Shows complete order history for all customers:
- Customer information
- Order details
- Item counts
- Payment information

## 🔧 Requirements

- Python 3.7+
- faker (for generating synthetic data)
- pandas (for data manipulation)
- sqlite3 (included in Python standard library)

## 📈 Example Output

### After running `generate_data.py`:
```
✓ Created customers.csv with 100 rows
✓ Created products.csv with 50 rows
✓ Created orders.csv with 80 rows
✓ Created order_items.csv with 150 rows
✓ Created payments.csv with 80 rows
```

### After running `ingest_sqlite.py`:
```
✓ Loaded customers: 100 rows
✓ Loaded products: 50 rows
✓ Loaded orders: 80 rows
✓ Loaded order_items: 150 rows
✓ Loaded payments: 80 rows
```

### After running `run_queries.py`:
```
Total rows: 150
[Formatted table with customer_name, product_name, quantity, order_amount, order_date]
```

## 🛠️ Development

All scripts include automatic dependency installation, so they will attempt to install missing packages automatically when run.

## 📄 License

This is an educational project for data engineering practice.

