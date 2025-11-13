"""
View SQLite database contents in a readable format.
"""

import sqlite3
import pandas as pd

db_path = "database/ecommerce.db"

try:
    conn = sqlite3.connect(db_path)
    
    # Get all table names
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    
    print("="*80)
    print("DATABASE: ecommerce.db")
    print("="*80)
    print(f"\nTables found: {', '.join(tables)}\n")
    
    # Show data from each table
    for table in tables:
        df = pd.read_sql_query(f"SELECT * FROM {table} LIMIT 10", conn)
        print(f"\n{'='*80}")
        print(f"TABLE: {table} (showing first 10 rows)")
        print(f"{'='*80}")
        print(f"Total rows: {pd.read_sql_query(f'SELECT COUNT(*) as count FROM {table}', conn)['count'].iloc[0]}")
        print("\n" + df.to_string(index=False))
        print()
    
    conn.close()
    print("="*80)
    print("✓ Database view completed!")
    
except Exception as e:
    print(f"Error: {e}")

