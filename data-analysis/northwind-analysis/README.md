# Northwind Database — SQL & Pandas Analysis

**Epochs '26 · Assignment 2**

## Overview

This project analyzes the [Northwind SQLite database](https://github.com/jpwhite3/northwind-SQLite3), a classic sample dataset that models a small trading company (Northwind Traders) selling specialty foods to customers worldwide. It contains customers, orders, order line items, products, categories, suppliers, employees, and shippers.

This fork of the dataset includes an extended, synthetic order history spanning **2012–2023**, giving a larger dataset to analyze trends over time than the original 1996–1998 Northwind demo data.

### Database file

The database file (`northwind.db`) is **not included in this repo** (it's ~24 MB). To reproduce this analysis:
1. Download it from: https://github.com/jpwhite3/northwind-SQLite3/raw/main/dist/northwind.db
2. Place it in the same folder as `analysis.ipynb` and `queries.sql`

### Key tables used

| Table | Purpose |
|---|---|
| `Orders` | One row per order (date, customer, employee) |
| `"Order Details"` | Line items per order (product, quantity, unit price, discount) — note the space in the table name requires double quotes in SQL |
| `Products` | Product catalog, linked to categories & suppliers |
| `Customers` | Customer companies and locations |
| `Categories` | Product category names |

Revenue for every query in this project is calculated per line item as:
```
revenue = UnitPrice × Quantity × (1 − Discount)
```

## Business Questions

1. What are the **top 10 selling products** by revenue?
2. Who are the **top 10 customers** by total revenue?
3. What do **monthly sales trends** look like over time?
4. Which **product categories** perform best?
5. How often do customers purchase — what's their **purchase frequency**?

## Files in this repository

| File | Description |
|---|---|
| `queries.sql` | All 5 SQL queries, tested against the live database |
| `analysis.ipynb` | Loads each query into Pandas, explores the data, and produces charts |
| `README.md` | This file |
| `images/` | Screenshots of each query's actual output (table + chart), used below |

## SQL Query Output Screenshots

**Query 1 — Top 10 Selling Products**

Revenue per line item is calculated as `UnitPrice * Quantity * (1 - Discount)`, then summed per product.

![Top 10 Products Table](images/query1_top_products_table.png)
![Top 10 Products Chart](images/query1_top_products_chart.png)

**Query 2 — Top 10 Customers by Revenue**

![Top 10 Customers Table](images/query2_top_customers_table.png)
![Top 10 Customers Chart](images/query2_top_customers_chart.png)

**Query 3 — Monthly Sales Trend (2012–2023)**

![Monthly Sales Trend Table](images/query3_monthly_trend_table.png)
![Monthly Sales Trend Chart](images/query3_monthly_trend_chart.png)

**Query 4 — Best-Performing Product Categories**

![Category Performance Table](images/query4_categories_table.png)
![Category Performance Chart](images/query4_categories_chart.png)

**Query 5 — Customer Purchase Frequency** (top 10 customers by order count)

`avg_days_between_orders` is computed with a `LAG()` window function per customer, then averaged across each customer's order history.

![Purchase Frequency Table](images/query5_purchase_frequency_table.png)
![Purchase Frequency Chart](images/query5_purchase_frequency_chart.png)

## Key Business Insights

1. **Revenue is concentrated in a small set of high-value products.** `Côte de Blaye` alone generates roughly double the revenue of the next closest product in the top 10 — a supply disruption on top SKUs would meaningfully hurt overall sales.

2. **Beverages is the strongest category by both total revenue and revenue-per-order.** It leads all 8 categories in total revenue ($92.2M) and also has the highest revenue-per-order ($6,215), ahead of Confections and Meat/Poultry — suggesting Beverages customers buy in higher-value baskets, not just higher volumes.

3. **Top customer revenue is spread across many accounts, not concentrated in one or two "whales."** The top 10 customers by revenue cluster tightly together (all between $5.4M–$6.2M), unlike the product list where the #1 product dominates. This is a healthier revenue-risk profile.

4. **High-value customers order frequently and consistently.** The customers with the most orders reorder roughly every 19–21 days on average — faster than the company-wide average gap of ~23–24 days — making them strong candidates for loyalty programs or dedicated account management.

5. **Sales show a recurring seasonal pattern, not just random monthly noise.** Average revenue by calendar month (aggregated across all years) shows some months consistently outperform others, suggesting demand planning, staffing, and purchasing decisions should account for this recurring seasonal cycle rather than reacting only to the most recent month's numbers.

### Suggested follow-ups
- Build a loyalty/retention program targeting the frequent, high-order-count customer cohort.
- Review supplier and inventory risk for the most revenue-concentrated products, especially Côte de Blaye.
- Use the identified seasonal pattern to inform staffing and purchasing forecasts ahead of historically stronger months.

## How to Reproduce

```bash
pip install pandas matplotlib jupyter
# place northwind.db in this same folder, then:
jupyter notebook analysis.ipynb
# Run → Run All Cells
```
