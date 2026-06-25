import os
import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_synthetic_data(num_rows=5000, output_path="data/raw_sales_data.csv"):
    print(f"Generating {num_rows} rows of synthetic retail sales data...")
    
    # Set seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Define values
    regions = ['North', 'South', 'East', 'West']
    payment_methods = ['Credit Card', 'Debit Card', 'UPI', 'Cash']
    
    categories = {
        'Electronics': (50.0, 1200.0),
        'Clothing': (15.0, 150.0),
        'Home & Kitchen': (20.0, 500.0),
        'Beauty': (10.0, 200.0),
        'Sports': (10.0, 300.0),
        'Books': (5.0, 80.0)
    }
    
    start_date = datetime(2025, 1, 1)
    end_date = datetime(2025, 12, 31)
    date_range_days = (end_date - start_date).days
    
    data = []
    
    for i in range(num_rows):
        tx_id = f"TX{100000 + i}"
        
        # Generate random date
        random_days = random.randint(0, date_range_days)
        tx_date = start_date + timedelta(days=random_days)
        tx_date_str = tx_date.strftime('%Y-%m-%d')
        
        # Customer details
        cust_id = f"C{random.randint(1000, 2500)}"
        gender = random.choice(['Male', 'Female', 'Non-binary'])
        age = random.randint(18, 75)
        
        # Product details
        category = random.choice(list(categories.keys()))
        min_p, max_p = categories[category]
        price = round(random.uniform(min_p, max_p), 2)
        quantity = random.choice([1, 2, 3, 4, 5])
        total_amount = round(price * quantity, 2)
        
        region = random.choice(regions)
        payment = random.choice(payment_methods)
        
        data.append([
            tx_id, tx_date_str, cust_id, gender, age, 
            category, quantity, price, total_amount, 
            region, payment
        ])
        
    columns = [
        'Transaction_ID', 'Date', 'Customer_ID', 'Gender', 'Age', 
        'Product_Category', 'Quantity', 'Price_Per_Unit', 'Total_Amount', 
        'Region', 'Payment_Method'
    ]
    
    df = pd.DataFrame(data, columns=columns)
    
    # Introduce deliberate noise & anomalies for data cleaning demonstration
    print("Introducing deliberate anomalies (missing values, duplicates, typos)...")
    
    # 1. Missing values (NaNs)
    # Age: ~5% missing
    age_null_indices = df.sample(frac=0.05, random_state=42).index
    df.loc[age_null_indices, 'Age'] = np.nan
    
    # Gender: ~4% missing
    gender_null_indices = df.sample(frac=0.04, random_state=43).index
    df.loc[gender_null_indices, 'Gender'] = np.nan
    
    # Product Category: ~3% missing
    cat_null_indices = df.sample(frac=0.03, random_state=44).index
    df.loc[cat_null_indices, 'Product_Category'] = np.nan
    
    # 2. Duplicate rows (~2% duplicated)
    duplicate_indices = df.sample(frac=0.02, random_state=45).index
    df_duplicates = df.loc[duplicate_indices].copy()
    df = pd.concat([df, df_duplicates], ignore_index=True)
    
    # 3. String casing inconsistency in Product Category and Region
    casing_indices = df.sample(frac=0.05, random_state=46).index
    df.loc[casing_indices, 'Product_Category'] = df.loc[casing_indices, 'Product_Category'].str.lower()
    
    casing_indices_region = df.sample(frac=0.05, random_state=47).index
    df.loc[casing_indices_region, 'Region'] = df.loc[casing_indices_region, 'Region'].str.upper()
    
    # Ensure directories exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Export to CSV
    df.to_csv(output_path, index=False)
    print(f"Dataset successfully created at {output_path}!")
    print(f"Final shape: {df.shape}")
    print(df.head())

if __name__ == "__main__":
    # If run from scripts/ folder, resolve path properly
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    target_path = os.path.join(project_root, "data", "raw_sales_data.csv")
    generate_synthetic_data(output_path=target_path)
