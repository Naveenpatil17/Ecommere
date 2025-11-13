"""
Export database schema to SQL format.
Creates a readable SQL file showing the database structure.
"""

import sqlite3
import os

db_path = "database/ecommerce.db"
output_file = "database/ecommerce_schema.sql"

try:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Get all table names
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    tables = [row[0] for row in cursor.fetchall()]
    
    # Start building SQL output
    sql_output = []
    sql_output.append("-- E-commerce Database Schema")
    sql_output.append("-- Generated from: ecommerce.db")
    sql_output.append("-- " + "="*70)
    sql_output.append("")
    
    # Export schema for each table
    for table in tables:
        sql_output.append(f"-- Table: {table}")
        sql_output.append(f"-- " + "-"*70)
        
        # Get CREATE TABLE statement
        cursor.execute(f"SELECT sql FROM sqlite_master WHERE type='table' AND name='{table}'")
        create_sql = cursor.fetchone()[0]
        sql_output.append(create_sql)
        sql_output.append("")
        
        # Get row count
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        row_count = cursor.fetchone()[0]
        sql_output.append(f"-- Total rows: {row_count}")
        sql_output.append("")
        
        # Get column information
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        sql_output.append("-- Columns:")
        for col in columns:
            col_id, col_name, col_type, not_null, default_val, pk = col
            pk_str = " PRIMARY KEY" if pk else ""
            not_null_str = " NOT NULL" if not_null else ""
            default_str = f" DEFAULT {default_val}" if default_val else ""
            sql_output.append(f"--   {col_name} ({col_type}{pk_str}{not_null_str}{default_str})")
        sql_output.append("")
        sql_output.append("")
    
    # Get indexes
    cursor.execute("SELECT name, sql FROM sqlite_master WHERE type='index' AND sql IS NOT NULL")
    indexes = cursor.fetchall()
    
    if indexes:
        sql_output.append("-- Indexes")
        sql_output.append("-- " + "-"*70)
        for idx_name, idx_sql in indexes:
            sql_output.append(f"-- Index: {idx_name}")
            sql_output.append(idx_sql)
            sql_output.append("")
    
    # Write to file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sql_output))
    
    conn.close()
    
    print("="*80)
    print("✅ Database schema exported successfully!")
    print("="*80)
    print(f"\nOutput file: {os.path.abspath(output_file)}")
    print(f"\nExported {len(tables)} tables:")
    for table in tables:
        cursor_temp = sqlite3.connect(db_path).cursor()
        cursor_temp.execute(f"SELECT COUNT(*) FROM {table}")
        count = cursor_temp.fetchone()[0]
        print(f"  - {table}: {count} rows")
        cursor_temp.close()
    
    print(f"\n✓ Open {output_file} to view the SQL schema!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

