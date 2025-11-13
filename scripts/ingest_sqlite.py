"""
Ingest CSV files into SQLite database.
Creates database/ecommerce.db and loads all CSV data.
"""

import os
import sys
import subprocess
import sqlite3

# Auto-install required libraries
def install_package(package):
    """Install a package if not available."""
    try:
        __import__(package)
    except ImportError:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# Install dependencies
install_package("pandas")

import pandas as pd

# Create database directory if it doesn't exist
db_dir = "database"
os.makedirs(db_dir, exist_ok=True)

# Database path
db_path = os.path.join(db_dir, "ecommerce.db")

# Remove existing database if it exists
if os.path.exists(db_path):
    os.remove(db_path)
    print(f"Removed existing database: {db_path}")

# Connect to SQLite database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("Creating database schema...")

# Read and execute create_tables.sql
sql_file = "sql/create_tables.sql"
if os.path.exists(sql_file):
    with open(sql_file, 'r') as f:
        sql_script = f.read()
        cursor.executescript(sql_script)
    print("✓ Schema created from create_tables.sql")
else:
    # Create tables directly if SQL file doesn't exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            customer_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            address TEXT,
            city TEXT,
            country TEXT,
            created_at TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT NOT NULL,
            category TEXT,
            price REAL NOT NULL,
            description TEXT,
            stock_quantity INTEGER,
            created_at TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            total_amount REAL NOT NULL,
            status TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            payment_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            payment_method TEXT NOT NULL,
            amount REAL NOT NULL,
            payment_date TEXT NOT NULL,
            status TEXT,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        )
    """)
    print("✓ Schema created directly")

# Data directory
data_dir = "data"

# Function to load CSV into table
def load_csv_to_table(csv_file, table_name):
    """Load CSV file into SQLite table."""
    csv_path = os.path.join(data_dir, csv_file)
    
    if not os.path.exists(csv_path):
        print(f"⚠ Warning: {csv_path} not found. Skipping {table_name}.")
        return 0
    
    df = pd.read_csv(csv_path)
    
    # Insert data into table
    df.to_sql(table_name, conn, if_exists='append', index=False)
    
    row_count = len(df)
    print(f"✓ Loaded {table_name}: {row_count} rows")
    return row_count

print("\nLoading CSV files into database...")

# Load all CSV files
summary = {}
summary['customers'] = load_csv_to_table("customers.csv", "customers")
summary['products'] = load_csv_to_table("products.csv", "products")
summary['orders'] = load_csv_to_table("orders.csv", "orders")
summary['order_items'] = load_csv_to_table("order_items.csv", "order_items")
summary['payments'] = load_csv_to_table("payments.csv", "payments")

# Commit changes
conn.commit()

# Print summary
print("\n" + "="*50)
print("✅ Database ingestion completed successfully!")
print("="*50)
print(f"\nDatabase location: {os.path.abspath(db_path)}")
print("\nSummary of rows inserted:")
for table, count in summary.items():
    print(f"  - {table}: {count} rows")

# Verify data
print("\nVerifying data...")
for table in summary.keys():
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"  - {table}: {count} rows in database")

# Close connection
conn.close()
print("\n✓ Database connection closed.")

