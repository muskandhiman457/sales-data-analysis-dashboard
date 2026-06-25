-- SQL Analysis Queries for Sales Data

-- 1. High-Level KPI Summary
-- Calculates overall revenue, transactions, items sold, and Average Order Value (AOV)
-- QUERY_START: overall_kpis
SELECT 
    ROUND(SUM(Total_Amount), 2) AS Total_Revenue,
    COUNT(Transaction_ID) AS Total_Transactions,
    SUM(Quantity) AS Total_Units_Sold,
    ROUND(AVG(Total_Amount), 2) AS Average_Order_Value
FROM sales;
-- QUERY_END: overall_kpis


-- 2. Monthly Revenue Trend & Monthly Growth Rate
-- Uses window functions (LAG) to calculate month-over-month (MoM) revenue growth
-- QUERY_START: monthly_growth
WITH MonthlySales AS (
    SELECT 
        strftime('%Y-%m', Date) AS Month,
        ROUND(SUM(Total_Amount), 2) AS Revenue,
        COUNT(Transaction_ID) AS Transactions
    FROM sales
    GROUP BY Month
)
SELECT 
    Month,
    Revenue,
    Transactions,
    LAG(Revenue, 1) OVER (ORDER BY Month) AS Previous_Month_Revenue,
    ROUND(
        ((Revenue - LAG(Revenue, 1) OVER (ORDER BY Month)) / LAG(Revenue, 1) OVER (ORDER BY Month)) * 100, 
        2
    ) AS MoM_Growth_Percent
FROM MonthlySales;
-- QUERY_END: monthly_growth


-- 3. Regional Performance Analysis
-- Aggregates sales and calculates regional percentage contribution to total revenue
-- QUERY_START: regional_performance
WITH TotalSales AS (
    SELECT SUM(Total_Amount) AS Grand_Total FROM sales
)
SELECT 
    s.Region,
    COUNT(s.Transaction_ID) AS Total_Transactions,
    ROUND(SUM(s.Total_Amount), 2) AS Total_Revenue,
    ROUND((SUM(s.Total_Amount) / t.Grand_Total) * 100, 2) AS Revenue_Share_Percent,
    ROUND(AVG(s.Total_Amount), 2) AS Avg_Transaction_Value
FROM sales s, TotalSales t
GROUP BY s.Region
ORDER BY Total_Revenue DESC;
-- QUERY_END: regional_performance


-- 4. Product Category Performance
-- Ranks categories by revenue, items sold, and average price per unit
-- QUERY_START: product_performance
SELECT 
    Product_Category,
    SUM(Quantity) AS Units_Sold,
    ROUND(SUM(Total_Amount), 2) AS Total_Revenue,
    ROUND(AVG(Price_Per_Unit), 2) AS Avg_Price_Per_Unit
FROM sales
GROUP BY Product_Category
ORDER BY Total_Revenue DESC;
-- QUERY_END: product_performance


-- 5. Customer Demographic Analysis (Age Groups & Gender)
-- Segments customers into age brackets and gender to examine revenue generation
-- QUERY_START: demographic_performance
WITH Demographics AS (
    SELECT 
        Gender,
        CASE 
            WHEN Age BETWEEN 18 AND 25 THEN '18-25'
            WHEN Age BETWEEN 26 AND 35 THEN '26-35'
            WHEN Age BETWEEN 36 AND 50 THEN '36-50'
            WHEN Age BETWEEN 51 AND 65 THEN '51-65'
            ELSE '66+'
        END AS Age_Group,
        Total_Amount
    FROM sales
)
SELECT 
    Age_Group,
    Gender,
    COUNT(*) AS Order_Count,
    ROUND(SUM(Total_Amount), 2) AS Total_Revenue,
    ROUND(AVG(Total_Amount), 2) AS Avg_Order_Value
FROM Demographics
GROUP BY Age_Group, Gender
ORDER BY Age_Group, Total_Revenue DESC;
-- QUERY_END: demographic_performance


-- 6. Payment Method Analysis
-- Examines payment preferences to identify transaction volume and value trends
-- QUERY_START: payment_performance
SELECT 
    Payment_Method,
    COUNT(Transaction_ID) AS Transaction_Count,
    ROUND(SUM(Total_Amount), 2) AS Total_Revenue,
    ROUND((COUNT(Transaction_ID) * 100.0 / (SELECT COUNT(*) FROM sales)), 2) AS Transaction_Share_Percent
FROM sales
GROUP BY Payment_Method
ORDER BY Total_Revenue DESC;
-- QUERY_END: payment_performance
