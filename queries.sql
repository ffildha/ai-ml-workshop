/* ==========================================================================
   Epochs '26 - Assignment 2: Northwind SQL Analysis
   Database: northwind.db (SQLite)
   ========================================================================== */

/* --------------------------------------------------------------------------
   1. TOP 10 SELLING PRODUCTS (by revenue, accounting for discounts)
   -------------------------------------------------------------------------- */
SELECT
    p.ProductID,
    p.ProductName,
    c.CategoryName,
    SUM(od.Quantity)                                        AS total_units_sold,
    ROUND(SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)), 2) AS total_revenue
FROM "Order Details" od
JOIN Products p   ON p.ProductID = od.ProductID
JOIN Categories c ON c.CategoryID = p.CategoryID
GROUP BY p.ProductID, p.ProductName, c.CategoryName
ORDER BY total_revenue DESC
LIMIT 10;


/* --------------------------------------------------------------------------
   2. TOP 10 CUSTOMERS BY REVENUE
   -------------------------------------------------------------------------- */
SELECT
    cu.CustomerID,
    cu.CompanyName,
    cu.Country,
    COUNT(DISTINCT o.OrderID)                                    AS total_orders,
    ROUND(SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)), 2) AS total_revenue
FROM Customers cu
JOIN Orders o        ON o.CustomerID = cu.CustomerID
JOIN "Order Details" od ON od.OrderID = o.OrderID
GROUP BY cu.CustomerID, cu.CompanyName, cu.Country
ORDER BY total_revenue DESC
LIMIT 10;


/* --------------------------------------------------------------------------
   3. MONTHLY SALES TRENDS
   -------------------------------------------------------------------------- */
SELECT
    strftime('%Y', o.OrderDate)                                   AS year,
    strftime('%m', o.OrderDate)                                   AS month,
    strftime('%Y-%m', o.OrderDate)                                AS year_month,
    COUNT(DISTINCT o.OrderID)                                     AS total_orders,
    ROUND(SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)), 2)  AS total_revenue
FROM Orders o
JOIN "Order Details" od ON od.OrderID = o.OrderID
GROUP BY year_month
ORDER BY year_month;


/* --------------------------------------------------------------------------
   4. BEST-PERFORMING PRODUCT CATEGORIES
   -------------------------------------------------------------------------- */
SELECT
    c.CategoryID,
    c.CategoryName,
    COUNT(DISTINCT p.ProductID)                                    AS num_products,
    SUM(od.Quantity)                                               AS total_units_sold,
    ROUND(SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)), 2)   AS total_revenue,
    ROUND(SUM(od.UnitPrice * od.Quantity * (1 - od.Discount))
          / COUNT(DISTINCT o.OrderID), 2)                          AS revenue_per_order
FROM Categories c
JOIN Products p         ON p.CategoryID = c.CategoryID
JOIN "Order Details" od ON od.ProductID = p.ProductID
JOIN Orders o           ON o.OrderID = od.OrderID
GROUP BY c.CategoryID, c.CategoryName
ORDER BY total_revenue DESC;


/* --------------------------------------------------------------------------
   5. CUSTOMER PURCHASE FREQUENCY
   (orders per customer, and average days between orders)
   -------------------------------------------------------------------------- */
WITH customer_orders AS (
    SELECT
        cu.CustomerID,
        cu.CompanyName,
        o.OrderID,
        o.OrderDate,
        LAG(o.OrderDate) OVER (PARTITION BY cu.CustomerID ORDER BY o.OrderDate) AS prev_order_date
    FROM Customers cu
    JOIN Orders o ON o.CustomerID = cu.CustomerID
)
SELECT
    CustomerID,
    CompanyName,
    COUNT(OrderID)                                                              AS total_orders,
    MIN(OrderDate)                                                              AS first_order,
    MAX(OrderDate)                                                              AS last_order,
    ROUND(AVG(julianday(OrderDate) - julianday(prev_order_date)), 1)            AS avg_days_between_orders
FROM customer_orders
GROUP BY CustomerID, CompanyName
ORDER BY total_orders DESC;
