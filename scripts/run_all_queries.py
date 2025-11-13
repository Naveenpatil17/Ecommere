"""
Run all SQL queries from the sql/ directory and display results.
"""

import os
import sys
import subprocess
import sqlite3
import glob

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

# Database path
db_path = "database/ecommerce.db"

# Check if database exists
if not os.path.exists(db_path):
    print(f"❌ Error: Database not found at {db_path}")
    print("Please run ingest_sqlite.py first to create the database.")
    sys.exit(1)

# Get all SQL query files (excluding create_tables.sql)
sql_dir = "sql"
query_files = [
    "join_query.sql",
    "revenue_by_category.sql",
    "top_customers_by_spending.sql",
    "products_low_stock.sql",
    "monthly_sales_report.sql",
    "customer_order_history.sql"
]

try:
    # Connect to database
    print(f"Connecting to database: {db_path}\n")
    conn = sqlite3.connect(db_path)
    
    # Run each query
    for sql_file in query_files:
        sql_path = os.path.join(sql_dir, sql_file)
        
        if not os.path.exists(sql_path):
            print(f"⚠ Warning: {sql_path} not found. Skipping...\n")
            continue
        
        print("="*80)
        print(f"QUERY: {sql_file}")
        print("="*80)
        
        # Read SQL query
        with open(sql_path, 'r') as f:
            query = f.read()
        
        # Execute query
        df = pd.read_sql_query(query, conn)
        
        # Display results
        if len(df) == 0:
            print("No results found.\n")
        else:
            # Display as formatted table
            pd.set_option('display.max_columns', None)
            pd.set_option('display.width', None)
            pd.set_option('display.max_colwidth', 40)
            
            print(f"\nTotal rows: {len(df)}")
            print("\n" + "-"*80)
            print(df.to_string(index=False))
            print("-"*80)
            
            # Display summary statistics for numeric columns
            numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
            if len(numeric_cols) > 0:
                print("\nSummary Statistics:")
                for col in numeric_cols:
                    if df[col].sum() != 0:  # Only show if there's data
                        if 'amount' in col.lower() or 'revenue' in col.lower() or 'spent' in col.lower() or 'price' in col.lower():
                            print(f"  - Total {col}: ${df[col].sum():,.2f}")
                            print(f"  - Average {col}: ${df[col].mean():,.2f}")
                        else:
                            print(f"  - Total {col}: {df[col].sum():,}")
                            print(f"  - Average {col}: {df[col].mean():.2f}")
        
        print("\n")
    
    # Close connection
    conn.close()
    print("="*80)
    print("✓ All queries executed successfully!")
    print("="*80)
    
except sqlite3.Error as e:
    print(f"❌ Database error: {e}")
    sys.exit(1)
except FileNotFoundError as e:
    print(f"❌ File not found: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

