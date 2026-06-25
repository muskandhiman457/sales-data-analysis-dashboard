import os
import sqlite3
import pandas as pd

def run_sql_analysis():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    
    db_path = os.path.join(project_root, "data", "sales.db")
    schema_path = os.path.join(project_root, "sql", "schema.sql")
    queries_path = os.path.join(project_root, "sql", "analysis_queries.sql")
    csv_path = os.path.join(project_root, "data", "cleaned_sales_data.csv")
    report_dir = os.path.join(project_root, "reports")
    report_path = os.path.join(report_dir, "sql_analysis_results.txt")
    
    os.makedirs(report_dir, exist_ok=True)
    
    print("Connecting to SQLite Database...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 1. Execute Schema
    print("Setting up database schema...")
    with open(schema_path, 'r') as f:
        schema_sql = f.read()
    cursor.executescript(schema_sql)
    conn.commit()
    print("Schema created successfully.")
    
    # 2. Load Cleaned CSV into SQL
    print("Loading cleaned sales data into database...")
    df = pd.read_csv(csv_path)
    df.to_sql('sales', conn, if_exists='append', index=False)
    conn.commit()
    print(f"Loaded {len(df)} records into the 'sales' table.")
    
    # 3. Read and Parse Queries
    print("Running SQL analytical queries...")
    with open(queries_path, 'r') as f:
        queries_content = f.read()
        
    # Parse queries by block markers
    queries = {}
    lines = queries_content.split('\n')
    current_query_name = None
    current_query_lines = []
    
    for line in lines:
        if line.strip().startswith("-- QUERY_START:"):
            current_query_name = line.split("-- QUERY_START:")[1].strip()
            current_query_lines = []
        elif line.strip().startswith("-- QUERY_END:"):
            if current_query_name:
                queries[current_query_name] = "\n".join(current_query_lines).strip()
                current_query_name = None
        elif current_query_name is not None:
            current_query_lines.append(line)
            
    # Run queries and build report
    report_sections = []
    
    query_descriptions = {
        'overall_kpis': "1. High-Level KPI Summary",
        'monthly_growth': "2. Monthly Revenue Trend & MoM Growth Rate",
        'regional_performance': "3. Regional Sales Performance & Revenue Share",
        'product_performance': "4. Product Category Performance",
        'demographic_performance': "5. Customer Demographic Analysis (Age & Gender)",
        'payment_performance': "6. Payment Method Preferences"
    }
    
    for query_id, sql in queries.items():
        title = query_descriptions.get(query_id, f"Query: {query_id}")
        print(f"\nRunning: {title}...")
        
        # Execute query into pandas DataFrame for pretty representation
        df_result = pd.read_sql_query(sql, conn)
        
        # Format printing
        section_text = f"=== {title} ===\n"
        section_text += df_result.to_string(index=False) + "\n\n"
        print(df_result.to_string(index=False))
        
        report_sections.append(section_text)
        
    # Write to report file
    with open(report_path, 'w') as f:
        f.write("==================================================\n")
        f.write("      RETAIL SALES DATABASE SQL ANALYSIS REPORT   \n")
        f.write("==================================================\n\n")
        f.write("\n".join(report_sections))
        
    print(f"\nSQL analysis completed. Detailed report saved to: {report_path}")
    conn.close()

if __name__ == "__main__":
    run_sql_analysis()
