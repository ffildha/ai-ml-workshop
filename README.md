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

## SQL Query Output (samples)

**Top 3 products by revenue:**
| ProductName | CategoryName | total_units_sold | total_revenue |
|---|---|---|---|
| Côte de Blaye | Beverages | 202,234 | $53,265,895.23 |
| Thüringer Rostbratwurst | Meat/Poultry | 199,010 | $24,623,469.23 |
| Mishi Kobe Niku | Meat/Poultry | 200,258 | $19,423,037.50 |

**Top 3 customers by revenue:**
| CompanyName | total_orders | total_revenue |
|---|---|---|
| B's Beverages | 210 | $6,154,115.34 |
| Hungry Coyote Import Store | 198 | $5,698,023.67 |
| Rancho grande | 194 | $5,559,110.08 |

**Category performance (all 8 categories, sorted by revenue):**
| CategoryName | total_revenue | revenue_per_order |
|---|---|---|
| Beverages | $92,163,184.18 | $6,215.48 |
| Confections | $66,337,803.06 | $4,453.70 |
| Meat/Poultry | $64,881,147.97 | $4,757.03 |
| Dairy Products | $58,018,116.78 | $3,979.02 |
| Condiments | $55,795,126.78 | $3,800.24 |
| Seafood | $49,921,604.17 | $3,377.65 |
| Produce | $32,701,119.88 | $2,468.57 |
| Grains/Cereals | $28,568,530.34 | $2,053.81 |

*(Full outputs for all 5 queries, including monthly trends and purchase frequency, are in `analysis.ipynb`, along with charts.)*

## Key Business Insights

1. **Revenue is concentrated in a small set of high-value products.** `Côte de Blaye` alone generates roughly double the revenue of the next closest product in the top 10 — a supply disruption on top SKUs would meaningfully hurt overall sales.

2. **Beverages is the strongest category by both total revenue and revenue-per-order.** It leads all 8 categories in total revenue ($92.2M) and also has the highest revenue-per-order ($6,215), ahead of Confections and Meat/Poultry — suggesting Beverages customers buy in higher-value baskets, not just higher volumes.

3. **Top customer revenue is spread across many accounts, not concentrated in one or two "whales."** The top 10 customers by revenue cluster tightly together (all between $5.4M–$6.2M), unlike the product list where the #1 product dominates. This is a healthier revenue-risk profile.

4. **High-value customers order frequently and consistently.** The customers with the most orders reorder roughly every 19–21 days on average — faster than the company-wide average gap of ~23–24 days — making them strong candidates for loyalty programs or dedicated account management.

5. **Sales show a recurring seasonal pattern, not just random monthly noise.** Average revenue by calendar month (aggregated across all years) shows some months consistently outperform others, suggesting demand planning, staffing, and purchasing decisions should account for this recurring seasonal cycle rather than reacting only to the most recent month.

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
