"""
Run a specific SQL query file and display results.
Usage: python scripts/run_query.py <query_file>
Example: python scripts/run_query.py revenue_by_category.sql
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

# Database path
db_path = "database/ecommerce.db"

# Get query file from command line argument
if len(sys.argv) < 2:
    print("Usage: python scripts/run_query.py <query_file>")
    print("\nAvailable queries:")
    print("  - join_query.sql")
    print("  - revenue_by_category.sql")
    print("  - top_customers_by_spending.sql")
    print("  - products_low_stock.sql")
    print("  - monthly_sales_report.sql")
    print("  - customer_order_history.sql")
    sys.exit(1)

query_file = sys.argv[1]
sql_file = os.path.join("sql", query_file)

# Check if database exists
if not os.path.exists(db_path):
    print(f"❌ Error: Database not found at {db_path}")
    print("Please run ingest_sqlite.py first to create the database.")
    sys.exit(1)

# Check if SQL file exists
if not os.path.exists(sql_file):
    print(f"❌ Error: SQL file not found at {sql_file}")
    sys.exit(1)

try:
    # Connect to database
    print(f"Connecting to database: {db_path}")
    conn = sqlite3.connect(db_path)
    
    # Read SQL query
    print(f"Loading query from: {sql_file}")
    with open(sql_file, 'r') as f:
        query = f.read()
    
    # Execute query
    print("Executing query...")
    df = pd.read_sql_query(query, conn)
    
    # Display results
    print("\n" + "="*80)
    print(f"QUERY RESULTS: {query_file}")
    print("="*80)
    
    if len(df) == 0:
        print("No results found.")
    else:
        # Display as formatted table
        pd.set_option('display.max_columns', None)
        pd.set_option('display.width', None)
        pd.set_option('display.max_colwidth', 40)
        
        print(f"\nTotal rows: {len(df)}")
        print("\n" + "-"*80)
        print(df.to_string(index=False))
        print("-"*80)
        
        # Display summary statistics
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
        if len(numeric_cols) > 0:
            print("\nSummary Statistics:")
            for col in numeric_cols:
                if df[col].sum() != 0:
                    if 'amount' in col.lower() or 'revenue' in col.lower() or 'spent' in col.lower() or 'price' in col.lower():
                        print(f"  - Total {col}: ${df[col].sum():,.2f}")
                        print(f"  - Average {col}: ${df[col].mean():,.2f}")
                    else:
                        print(f"  - Total {col}: {df[col].sum():,}")
                        print(f"  - Average {col}: {df[col].mean():.2f}")
    
    # Close connection
    conn.close()
    print("\n✓ Query executed successfully!")
    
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

