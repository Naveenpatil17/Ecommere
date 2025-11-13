"""
Run SQL queries from sql/join_query.sql and display results.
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

# Check if database exists
if not os.path.exists(db_path):
    print(f"❌ Error: Database not found at {db_path}")
    print("Please run ingest_sqlite.py first to create the database.")
    sys.exit(1)

# SQL query file
sql_file = "sql/join_query.sql"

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
    print("QUERY RESULTS")
    print("="*80)
    
    if len(df) == 0:
        print("No results found.")
    else:
        # Display as formatted table
        pd.set_option('display.max_columns', None)
        pd.set_option('display.width', None)
        pd.set_option('display.max_colwidth', 30)
        
        print(f"\nTotal rows: {len(df)}")
        print("\n" + "-"*80)
        print(df.to_string(index=False))
        print("-"*80)
        
        # Display summary statistics
        print("\nSummary Statistics:")
        print(f"  - Total records: {len(df)}")
        if 'order_amount' in df.columns:
            print(f"  - Total order amount: ${df['order_amount'].sum():,.2f}")
            print(f"  - Average order amount: ${df['order_amount'].mean():,.2f}")
        if 'quantity' in df.columns:
            print(f"  - Total quantity: {df['quantity'].sum()}")
            print(f"  - Average quantity: {df['quantity'].mean():.2f}")
    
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
    sys.exit(1)

