# sales_analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import os


file_path = "sales_data.csv" 

if not os.path.exists(file_path):
    print(f"Error: File '{file_path}' not found. Please check the path.")
    exit()

df = pd.read_csv(file_path)

print("\n=== Preview of Data ===")
print(df.head())

print("\n=== Dataset Info ===")
print(df.info())

print("\n=== Summary Statistics ===")
print(df.describe())

if "Product" in df.columns and "Sales" in df.columns:
    sales_by_product = df.groupby("Product")["Sales"].sum().reset_index()
    sales_by_product = sales_by_product.sort_values(by="Sales", ascending=False)
    
    print("\n=== Total Sales by Product ===")
    print(sales_by_product)


    plt.figure(figsize=(10,6))
    plt.bar(sales_by_product["Product"], sales_by_product["Sales"], color="skyblue")
    plt.xlabel("Product")
    plt.ylabel("Total Sales")
    plt.title("Total Sales by Product")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("sales_by_product.png")
    print("\nChart saved as 'sales_by_product.png'")
else:
    print("\n'Product' or 'Sales' column not found in the CSV.")

if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])
    df["Month"] = df["Date"].dt.to_period("M")
    
    sales_by_month = df.groupby("Month")["Sales"].sum().reset_index()
    
    plt.figure(figsize=(10,6))
    plt.plot(sales_by_month["Month"].astype(str), sales_by_month["Sales"], marker="o")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.title("Monthly Sales Trend")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("monthly_sales_trend.png")
    print("Chart saved as 'monthly_sales_trend.png'")
else:
    print("\nNo 'Date' column found for time-based analysis.")
