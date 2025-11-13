"""
Generate synthetic E-commerce data using Faker and pandas.
Creates 5 CSV files: customers, products, orders, order_items, payments.
"""

import os
import sys
import subprocess
import random
from datetime import datetime, timedelta

# Auto-install required libraries
def install_package(package):
    """Install a package if not available."""
    try:
        __import__(package)
    except ImportError:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# Install dependencies
install_package("faker")
install_package("pandas")

from faker import Faker
import pandas as pd

# Initialize Faker
fake = Faker()
Faker.seed(42)  # For reproducibility
random.seed(42)

# Create data directory if it doesn't exist
data_dir = "data"
os.makedirs(data_dir, exist_ok=True)

print("Generating synthetic E-commerce data...")

# Generate Customers (100 rows)
print("Generating customers...")
customers = []
for i in range(1, 101):
    customers.append({
        "customer_id": i,
        "customer_name": fake.name(),
        "email": fake.email(),
        "phone": fake.phone_number(),
        "address": fake.street_address(),
        "city": fake.city(),
        "country": fake.country(),
        "created_at": fake.date_time_between(start_date="-2y", end_date="now").isoformat()
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv(os.path.join(data_dir, "customers.csv"), index=False)
print(f"✓ Created customers.csv with {len(customers)} rows")

# Generate Products (50 rows)
print("Generating products...")
categories = ["Electronics", "Clothing", "Books", "Home & Garden", "Sports", "Toys", "Food", "Beauty"]
products = []
for i in range(1, 51):
    products.append({
        "product_id": i,
        "product_name": fake.catch_phrase(),
        "category": random.choice(categories),
        "price": round(random.uniform(10.0, 500.0), 2),
        "description": fake.text(max_nb_chars=100),
        "stock_quantity": random.randint(0, 500),
        "created_at": fake.date_time_between(start_date="-1y", end_date="now").isoformat()
    })

products_df = pd.DataFrame(products)
products_df.to_csv(os.path.join(data_dir, "products.csv"), index=False)
print(f"✓ Created products.csv with {len(products)} rows")

# Generate Orders (80 rows)
print("Generating orders...")
orders = []
order_dates = []
for i in range(1, 81):
    customer_id = random.randint(1, 100)
    order_date = fake.date_time_between(start_date="-1y", end_date="now")
    order_dates.append(order_date)
    total_amount = round(random.uniform(50.0, 2000.0), 2)
    status = random.choice(["pending", "completed", "shipped", "cancelled"])
    
    orders.append({
        "order_id": i,
        "customer_id": customer_id,
        "order_date": order_date.isoformat(),
        "total_amount": total_amount,
        "status": status
    })

orders_df = pd.DataFrame(orders)
orders_df.to_csv(os.path.join(data_dir, "orders.csv"), index=False)
print(f"✓ Created orders.csv with {len(orders)} rows")

# Generate Order Items (150 rows)
print("Generating order items...")
order_items = []
order_item_id = 1
for order in orders:
    # Each order has 1-4 items
    num_items = random.randint(1, 4)
    order_total = 0
    
    for _ in range(num_items):
        product_id = random.randint(1, 50)
        product = products_df[products_df["product_id"] == product_id].iloc[0]
        quantity = random.randint(1, 5)
        unit_price = product["price"]
        subtotal = round(quantity * unit_price, 2)
        order_total += subtotal
        
        order_items.append({
            "order_item_id": order_item_id,
            "order_id": order["order_id"],
            "product_id": product_id,
            "quantity": quantity,
            "unit_price": unit_price,
            "subtotal": subtotal
        })
        order_item_id += 1
    
    # Update order total to match items
    orders_df.loc[orders_df["order_id"] == order["order_id"], "total_amount"] = round(order_total, 2)

# Update orders.csv with corrected totals
orders_df.to_csv(os.path.join(data_dir, "orders.csv"), index=False)

order_items_df = pd.DataFrame(order_items)
order_items_df.to_csv(os.path.join(data_dir, "order_items.csv"), index=False)
print(f"✓ Created order_items.csv with {len(order_items)} rows")

# Generate Payments (80 rows - one per order)
print("Generating payments...")
payment_methods = ["Credit Card", "Debit Card", "PayPal", "Bank Transfer", "Cash on Delivery"]
payments = []
for order in orders:
    payment_date = datetime.fromisoformat(order["order_date"]) + timedelta(hours=random.randint(0, 24))
    payments.append({
        "payment_id": order["order_id"],
        "order_id": order["order_id"],
        "payment_method": random.choice(payment_methods),
        "amount": order["total_amount"],
        "payment_date": payment_date.isoformat(),
        "status": random.choice(["completed", "pending", "failed"])
    })

payments_df = pd.DataFrame(payments)
payments_df.to_csv(os.path.join(data_dir, "payments.csv"), index=False)
print(f"✓ Created payments.csv with {len(payments)} rows")

print("\n" + "="*50)
print("✅ Data generation completed successfully!")
print("="*50)
print(f"\nSummary:")
print(f"  - customers.csv: {len(customers)} rows")
print(f"  - products.csv: {len(products)} rows")
print(f"  - orders.csv: {len(orders)} rows")
print(f"  - order_items.csv: {len(order_items)} rows")
print(f"  - payments.csv: {len(payments)} rows")
print(f"\nAll files saved to: {os.path.abspath(data_dir)}/")

