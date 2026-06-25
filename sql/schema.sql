-- Schema definition for the sales table
DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    Transaction_ID TEXT PRIMARY KEY,
    Date TEXT,
    Customer_ID TEXT,
    Gender TEXT,
    Age INTEGER,
    Product_Category TEXT,
    Quantity INTEGER,
    Price_Per_Unit REAL,
    Total_Amount REAL,
    Region TEXT,
    Payment_Method TEXT
);
