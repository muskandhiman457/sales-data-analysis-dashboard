import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_visualizations():
    print("Generating statistical charts using Seaborn and Matplotlib...")
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    
    db_path = os.path.join(project_root, "data", "sales.db")
    report_dir = os.path.join(project_root, "reports")
    os.makedirs(report_dir, exist_ok=True)
    
    # Establish connection
    conn = sqlite3.connect(db_path)
    
    # Set styling parameters for premium look
    sns.set_theme(style="whitegrid")
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
    plt.rcParams['figure.titlesize'] = 16
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['axes.labelsize'] = 12
    plt.rcParams['xtick.labelsize'] = 10
    plt.rcParams['ytick.labelsize'] = 10
    
    # Color palette
    brand_palette = ['#3B82F6', '#10B981', '#F59E0B', '#8B5CF6', '#EC4899', '#6366F1', '#6B7280']
    
    # ----------------------------------------------------
    # Chart 1: Monthly Sales Trend (Line Chart)
    # ----------------------------------------------------
    print("Generating Chart 1: Monthly Sales Trend...")
    query_monthly = """
        SELECT strftime('%Y-%m', Date) AS Month, SUM(Total_Amount) AS Revenue
        FROM sales
        GROUP BY Month
        ORDER BY Month;
    """
    df_monthly = pd.read_sql_query(query_monthly, conn)
    
    plt.figure(figsize=(10, 5))
    ax = sns.lineplot(
        data=df_monthly, x='Month', y='Revenue', 
        marker='o', color='#3B82F6', linewidth=2.5, markersize=8
    )
    plt.title("Monthly Revenue Performance (2025)", pad=15, fontweight='bold', color='#1E293B')
    plt.xlabel("Month", labelpad=10, fontweight='bold', color='#475569')
    plt.ylabel("Revenue ($)", labelpad=10, fontweight='bold', color='#475569')
    
    # Format y-axis to show in thousands ($k)
    import matplotlib.ticker as ticker
    formatter = ticker.FuncFormatter(lambda x, pos: f"${int(x/1000)}k")
    ax.yaxis.set_major_formatter(formatter)
    
    plt.xticks(rotation=45)
    plt.tight_layout()
    chart1_path = os.path.join(report_dir, "monthly_sales_trend.png")
    plt.savefig(chart1_path, dpi=300)
    plt.close()
    print(f"Chart 1 saved to: {chart1_path}")
    
    # ----------------------------------------------------
    # Chart 2: Revenue by Product Category (Horizontal Bar Chart)
    # ----------------------------------------------------
    print("Generating Chart 2: Revenue by Product Category...")
    query_product = """
        SELECT Product_Category, SUM(Total_Amount) AS Revenue
        FROM sales
        GROUP BY Product_Category
        ORDER BY Revenue DESC;
    """
    df_product = pd.read_sql_query(query_product, conn)
    
    plt.figure(figsize=(10, 6))
    ax = sns.barplot(
        data=df_product, x='Revenue', y='Product_Category', 
        palette='Blues_r', hue='Product_Category', legend=False
    )
    plt.title("Revenue Contribution by Product Category", pad=15, fontweight='bold', color='#1E293B')
    plt.xlabel("Total Revenue ($)", labelpad=10, fontweight='bold', color='#475569')
    plt.ylabel("Product Category", labelpad=10, fontweight='bold', color='#475569')
    
    # Add values on the bar
    for i, p in enumerate(ax.patches):
        width = p.get_width()
        ax.text(
            width + 20000, p.get_y() + p.get_height() / 2, 
            f"${width:,.0f}", 
            ha="left", va="center", fontsize=9, fontweight='bold', color='#334155'
        )
        
    ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, pos: f"${x*1e-6:.1f}M"))
    plt.tight_layout()
    chart2_path = os.path.join(report_dir, "revenue_by_category.png")
    plt.savefig(chart2_path, dpi=300)
    plt.close()
    print(f"Chart 2 saved to: {chart2_path}")
    
    # ----------------------------------------------------
    # Chart 3: Regional Sales Distribution (Donut Chart)
    # ----------------------------------------------------
    print("Generating Chart 3: Regional Sales Distribution...")
    query_region = """
        SELECT Region, SUM(Total_Amount) AS Revenue
        FROM sales
        GROUP BY Region
        ORDER BY Revenue DESC;
    """
    df_region = pd.read_sql_query(query_region, conn)
    
    plt.figure(figsize=(7, 7))
    colors = ['#1D4ED8', '#10B981', '#F59E0B', '#6B7280']
    plt.pie(
        df_region['Revenue'], labels=df_region['Region'], 
        autopct='%1.1f%%', startangle=140, 
        colors=colors, pctdistance=0.75,
        textprops={'fontsize': 11, 'fontweight': 'bold', 'color': '#1E293B'}
    )
    
    # Draw circle for donut chart
    centre_circle = plt.Circle((0,0), 0.55, fc='white')
    fig = plt.gcf()
    fig.gca().add_artist(centre_circle)
    
    plt.title("Revenue Share by Region", pad=15, fontweight='bold', color='#1E293B')
    plt.tight_layout()
    chart3_path = os.path.join(report_dir, "revenue_share_by_region.png")
    plt.savefig(chart3_path, dpi=300)
    plt.close()
    print(f"Chart 3 saved to: {chart3_path}")
    
    # ----------------------------------------------------
    # Chart 4: Sales by Customer Demographics (Grouped Bar Chart)
    # ----------------------------------------------------
    print("Generating Chart 4: Sales by Demographics...")
    query_demographics = """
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
            WHERE Gender != 'Unknown'
        )
        SELECT 
            Age_Group,
            Gender,
            SUM(Total_Amount) AS Total_Revenue
        FROM Demographics
        GROUP BY Age_Group, Gender
        ORDER BY Age_Group;
    """
    df_demo = pd.read_sql_query(query_demographics, conn)
    
    plt.figure(figsize=(10, 6))
    ax = sns.barplot(
        data=df_demo, x='Age_Group', y='Total_Revenue', hue='Gender', 
        palette=['#3B82F6', '#EC4899', '#8B5CF6']
    )
    plt.title("Revenue Distribution by Customer Age Group & Gender", pad=15, fontweight='bold', color='#1E293B')
    plt.xlabel("Customer Age Group", labelpad=10, fontweight='bold', color='#475569')
    plt.ylabel("Total Revenue ($)", labelpad=10, fontweight='bold', color='#475569')
    
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, pos: f"${int(x/1000)}k"))
    
    plt.legend(title='Gender', title_fontsize=11, loc='upper right')
    plt.tight_layout()
    chart4_path = os.path.join(report_dir, "demographic_revenue.png")
    plt.savefig(chart4_path, dpi=300)
    plt.close()
    print(f"Chart 4 saved to: {chart4_path}")
    
    conn.close()
    print("All visualizations generated successfully.")

if __name__ == "__main__":
    generate_visualizations()
