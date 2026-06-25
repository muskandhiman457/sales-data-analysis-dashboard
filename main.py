import os
import subprocess
import sys

def main():
    print("==================================================")
    
    # Resolve project root
    project_root = os.path.dirname(os.path.abspath(__file__))
    
    # Define script paths
    scripts = [
        ("1. Data Synthesis", os.path.join(project_root, "scripts", "generate_data.py")),
        ("2. Data Cleaning & Preprocessing", os.path.join(project_root, "scripts", "clean_data.py")),
        ("3. SQLite DB setup & SQL Analysis", os.path.join(project_root, "scripts", "run_analysis.py")),
        ("4. Seaborn Chart Generation", os.path.join(project_root, "scripts", "generate_charts.py"))
    ]
    
    for title, script_path in scripts:
        print(f"\n[RUNNING] {title}...")
        print("-" * 50)
        try:
            # Run script as subprocess using the current python executable
            result = subprocess.run(
                [sys.executable, script_path], 
                check=True, 
                text=True,
                capture_output=True
            )
            print(result.stdout)
            if result.stderr:
                print("Warnings/Messages:")
                print(result.stderr)
        except subprocess.CalledProcessError as e:
            print(f"\n[ERROR] Failed running {title}!")
            print(e.stderr)
            sys.exit(1)
            
    print("==================================================")
    print("   SALES DATA ANALYTICS PROJECT COMPLETED RUN!    ")
    print("==================================================")
    print("Output files generated:")
    print(" - Raw Data: data/raw_sales_data.csv")
    print(" - Clean Data: data/cleaned_sales_data.csv")
    print(" - Database: data/sales.db")
    print(" - Report: reports/sql_analysis_results.txt")
    print(" - Charts: reports/*.png")
    print("==================================================")

if __name__ == "__main__":
    main()
