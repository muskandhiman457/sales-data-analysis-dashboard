import os
import pandas as pd
import numpy as np

def clean_sales_data(input_path="data/raw_sales_data.csv", output_path="data/cleaned_sales_data.csv"):
    print("Starting data cleaning pipeline...")
    
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Raw data file not found at: {input_path}")
        
    # Load dataset
    df = pd.read_csv(input_path)
    initial_shape = df.shape
    print(f"Initial shape of raw dataset: {initial_shape}")
    
    # 1. Remove duplicate rows based on Transaction_ID (Primary Key)
    duplicates_count = df.duplicated(subset=['Transaction_ID']).sum()
    df = df.drop_duplicates(subset=['Transaction_ID'], keep='first')
    print(f"Removed {duplicates_count} duplicate Transaction_ID rows.")
    
    # 2. Standardize casing & strings
    # Region: Standardize to Title Case (e.g., 'NORTH' -> 'North')
    df['Region'] = df['Region'].astype(str).str.strip().str.title()
    
    # Product Category: Standardize to Title Case (e.g., 'electronics' -> 'Electronics')
    # Use fillna first to avoid float handling issues in string manipulation
    df['Product_Category'] = df['Product_Category'].fillna("Other")
    df['Product_Category'] = df['Product_Category'].astype(str).str.strip().str.title()
    
    # Fix category naming variations (like 'Home & Kitchen' vs 'Home & kitchen')
    # Title casing takes care of 'Home & Kitchen', but let's make sure it's clean
    df['Product_Category'] = df['Product_Category'].replace({
        'Home & Kitchen': 'Home & Kitchen'
    })
    
    # 3. Handle Missing Values
    # Age: Fill missing values with the median age (converted to integer)
    median_age = int(df['Age'].median())
    missing_ages = df['Age'].isnull().sum()
    df['Age'] = df['Age'].fillna(median_age).astype(int)
    print(f"Imputed {missing_ages} missing values in 'Age' with median age: {median_age}")
    
    # Gender: Fill missing values with 'Unknown'
    missing_genders = df['Gender'].isnull().sum()
    df['Gender'] = df['Gender'].fillna("Unknown").astype(str)
    print(f"Filled {missing_genders} missing values in 'Gender' with 'Unknown'")
    
    # Product Category missing values already handled and set to "Other"
    
    # 4. Standardize Data Types
    df['Date'] = pd.to_datetime(df['Date'])
    df['Quantity'] = df['Quantity'].astype(int)
    df['Price_Per_Unit'] = df['Price_Per_Unit'].astype(float)
    
    # Recalculate Total_Amount to ensure accuracy (rounding to 2 decimals)
    df['Total_Amount'] = round(df['Quantity'] * df['Price_Per_Unit'], 2)
    
    # Sort dataset by Date and Transaction_ID for clean ordering
    df = df.sort_values(by=['Date', 'Transaction_ID']).reset_index(drop=True)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save clean dataset
    df.to_csv(output_path, index=False)
    final_shape = df.shape
    print(f"Cleaned dataset saved to: {output_path}")
    print(f"Final shape: {final_shape}")
    print(f"Total rows removed: {initial_shape[0] - final_shape[0]} (Duplicates: {duplicates_count})")
    
    print("\nSample of Cleaned Data:")
    print(df.head())

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    input_file = os.path.join(project_root, "data", "raw_sales_data.csv")
    output_file = os.path.join(project_root, "data", "cleaned_sales_data.csv")
    clean_sales_data(input_path=input_file, output_path=output_file)
