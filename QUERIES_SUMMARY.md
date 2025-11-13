# SQL Queries Summary - Quick Reference

## 📊 Total Queries: **6**

---

## Query 1: `join_query.sql`
**Type:** Multi-table JOIN  
**Purpose:** Show customer orders with product details  
**Tables:** customers, orders, order_items, products (4 tables)  
**Output:** customer_name, product_name, quantity, order_amount, order_date  
**Why:** Core query to see complete order information  

---

## Query 2: `revenue_by_category.sql`
**Type:** Aggregation (GROUP BY)  
**Purpose:** Calculate revenue by product category  
**Tables:** products, order_items, orders (3 tables)  
**Output:** category, total_orders, total_revenue, avg_order_value, total_quantity_sold  
**Why:** Business needs to know which categories generate most revenue  

---

## Query 3: `top_customers_by_spending.sql`
**Type:** Aggregation with LIMIT  
**Purpose:** Identify top 20 customers by spending  
**Tables:** customers, orders (2 tables)  
**Output:** customer details, total_orders, total_spent, avg_order_value, dates  
**Why:** Identify VIP customers for loyalty programs  

---

## Query 4: `products_low_stock.sql`
**Type:** Filter with CASE statement  
**Purpose:** Alert for products needing restocking  
**Tables:** products, order_items (2 tables)  
**Output:** product details, stock_quantity, total_ordered, stock_status  
**Why:** Prevent stockouts - inventory management  

---

## Query 5: `monthly_sales_report.sql`
**Type:** Time series aggregation  
**Purpose:** Monthly sales performance metrics  
**Tables:** orders, order_items (2 tables)  
**Output:** month, total_orders, unique_customers, total_revenue, metrics  
**Why:** Track business growth and seasonal trends  

---

## Query 6: `customer_order_history.sql`
**Type:** Comprehensive JOIN  
**Purpose:** Complete order history with payments  
**Tables:** customers, orders, order_items, payments (4 tables)  
**Output:** Customer info, order details, item counts, payment info  
**Why:** Customer service and order tracking  

---

## 🎲 Fake Data Generation

**Library:** Faker (Python)  
**Method:** 
- Sequential IDs (1, 2, 3...)
- Random selection for relationships
- Faker generates realistic names, emails, addresses
- Random dates, prices, quantities
- All foreign keys properly linked

**Data Volume:**
- 100 customers
- 50 products  
- 80 orders
- 203 order items
- 80 payments

---

## 🔗 ID Relationships

```
customers (customer_id)
    ↓
orders (order_id, customer_id)
    ↓
order_items (order_item_id, order_id, product_id)
    ↑
products (product_id)
    ↓
payments (payment_id, order_id)
```

All IDs are automatically linked and validated!

