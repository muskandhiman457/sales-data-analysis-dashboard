# Sales Data Analysis Dashboard (SQL & Python)

An end-to-end data analytics case study demonstrating **data engineering (synthesis, cleaning, and preparation)**, **relational database modeling (SQL, schema design, and analytical querying)**, and **business intelligence reporting (exploratory data analysis & statistical plotting)**.

This project is tailored to demonstrate industry-standard data analyst competencies using Python (Pandas, Seaborn) and SQL (SQLite).

---

## Project Overview & Workflow

The workflow represents a typical data analytics lifecycle in a corporate environment:

```mermaid
graph TD
    A[Programmatic Data Generation] -->|Raw CSV with anomalies| B[Pandas Data Cleaning Pipeline]
    B -->|Clean CSV| C[SQLite Database Insertion]
    C -->|SQL Queries| D[Database Analytics Report]
    C -->|Seaborn / Matplotlib| E[Visual Trend Analysis & Insights]
```

1. **Phase 1 (Data Synthesis)**: Programmatically generated ~5,000 sales transactions with deliberately injected anomalies (null values, duplicates, mixed casings).
2. **Phase 2 (Data Cleaning)**: Utilized **Pandas** to clean, impute, parse, and standardize data structure.
3. **Phase 3 (SQL Database Analysis)**: Loaded clean datasets into **SQLite** and ran advanced analytic queries (CTEs, Window Functions) to extract KPI summaries.
4. **Phase 4 (Visual Reporting)**: Formatted and generated premium charts for business presentations.

---

## Directory Structure

```
sales-data-analysis-dashboard/
├── data/
│   ├── raw_sales_data.csv          # Generated raw dataset (dirty)
│   └── cleaned_sales_data.csv      # Preprocessed dataset (clean)
├── sql/
│   ├── schema.sql                  # SQLite schema definition
│   └── analysis_queries.sql        # Advanced analytics SQL queries
├── scripts/
│   ├── generate_data.py            # Generates synthetic CSV data
│   ├── clean_data.py               # Handles Pandas cleaning pipeline
│   ├── run_analysis.py            # SQLite loader and SQL runner
│   └── generate_charts.py          # Seaborn/Matplotlib visualization script
├── notebooks/
│   └── sales_analysis.ipynb        # Comprehensive Jupyter Notebook walkthrough
├── reports/                        # Exported statistical charts
│   ├── monthly_sales_trend.png
│   ├── revenue_by_category.png
│   ├── revenue_share_by_region.png
│   ├── demographic_revenue.png
│   └── sql_analysis_results.txt    # SQL query output summary report
├── .gitignore
└── README.md                       # Documentation
```

---

## Dataset Schema

The retail transaction dataset contains the following attributes:

| Field Name | Data Type | Key Type | Description |
|---|---|---|---|
| **Transaction_ID** | TEXT | PRIMARY KEY | Unique identifier for each retail purchase. |
| **Date** | TEXT | - | Date of the transaction (YYYY-MM-DD format). |
| **Customer_ID** | TEXT | - | Unique identifier mapping to the customer. |
| **Gender** | TEXT | - | Gender profile of customer (`Male`, `Female`, `Non-binary`, `Unknown`). |
| **Age** | INTEGER | - | Customer age (Imputed with dataset median if missing). |
| **Product_Category** | TEXT | - | Category vertical (`Electronics`, `Clothing`, `Beauty`, `Home & Kitchen`, `Sports`, `Books`, `Other`). |
| **Quantity** | INTEGER | - | Number of units purchased (1 to 5 units). |
| **Price_Per_Unit** | REAL | - | Retail unit cost ($). |
| **Total_Amount** | REAL | - | Calculated revenue (`Quantity * Price_Per_Unit`). |
| **Region** | TEXT | - | Store operational region (`North`, `South`, `East`, `West`). |
| **Payment_Method** | TEXT | - | Method utilized (`Credit Card`, `Debit Card`, `UPI`, `Cash`). |

---

## Data Cleaning Details (Python/Pandas)

To demonstrate robust cleaning capabilities, the pipeline resolves the following raw issues:
* **Duplicate records**: Removed duplicate transactions by sorting and dropping rows with matching `Transaction_ID` primary keys.
* **String Casing Inconsistencies**: Normalized all entries in text fields (`Region`, `Product_Category`) into Title Case.
* **Missing Age values**: Imputed missing `Age` integers using the dataset median value.
* **Missing Gender details**: Filled empty categorical items with `'Unknown'` to retain record integrity.
* **Calculation Verification**: Standardized column formats and validated `Total_Amount` values by recalculating price products.

---

## Key SQL Queries

Below is a featured query demonstrating **Common Table Expressions (CTEs)** and **Window Functions (`LAG`)** to track month-over-month (MoM) revenue trends:

```sql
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
```

---

## Business Insights & Visualizations

Detailed findings from executing this pipeline (5,000 retail transactions):
1. **High-Level KPIs**:
   * **Total Revenue**: $3.21 Million
   * **Transactions**: 5,000 orders
   * **Average Order Value (AOV)**: $642.41
   * **Units Sold**: 15,115 items
2. **Product Categories**:
   * **Electronics** is the leading product vertical, generating **$1.57 Million** in revenue (accounting for 49% of overall sales volume).
   * **Home & Kitchen** follows second at **$617k**.
3. **Regional Performance**:
   * **South** region is the top performer, accounting for **27.10%** ($870k) of total sales revenue. 
   * Performance is highly stable across other territories, hovering around **23-25%** revenue share.
4. **Demographics**:
   * Sales are distributed relatively evenly among customer genders and age groups (ages 36-50 represents the highest transaction bracket).
5. **Payment Methods**:
   * Payments are split almost equally (~25% each) across Debit Card, Cash, Credit Card, and UPI methods.

---

## How to Set Up & Run

To replicate the project workflow locally:

### 1. Prerequisites
Ensure Python is installed on your machine. Install the required analytics libraries:
```bash
pip install pandas numpy matplotlib seaborn
```

### 2. Generate and Clean Data
Run the synthesis and preprocessing scripts in order:
```bash
# Step 1: Synthesize raw dataset
python scripts/generate_data.py

# Step 2: Run Pandas cleaning pipeline
python scripts/clean_data.py
```

### 3. Run SQLite & SQL Analysis
Initialize the SQLite database schema and run SQL analytic reports:
```bash
# Step 3: Set up DB and run SQL queries
python scripts/run_analysis.py
```
*Outputs will print directly to the terminal, and a formal text report is compiled under `reports/sql_analysis_results.txt`.*

### 4. Create Visual Assets
Generate line, pie, and bar charts for reporting:
```bash
# Step 4: Export visual plots
python scripts/generate_charts.py
```
*Charts will be exported as high-resolution `.png` files under the `reports/` folder.*

### 5. Jupyter Notebook Walkthrough
Launch a Jupyter server and open `notebooks/sales_analysis.ipynb` to view the comprehensive, interactive report:
```bash
jupyter notebook notebooks/sales_analysis.ipynb
```
