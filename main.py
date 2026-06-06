import pandas as pd
import matplotlib.pyplot as plt

try:
    # =========================
    # Load Dataset
    # =========================
    df = pd.read_csv("data/sales_data.csv")

    print("=" * 50)
    print("DATASET LOADED SUCCESSFULLY")
    print("=" * 50)

    # Display first 5 rows
    print("\nFirst 5 Rows:")
    print(df.head())

    # Dataset Information
    print("\nDataset Information:")
    print(df.info())

    # =========================
    # Data Cleaning
    # =========================
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"])

    # Remove duplicates if any
    df = df.drop_duplicates()

    # =========================
    # Basic Analysis
    # =========================
    total_revenue = df["Total_Sales"].sum()
    average_revenue = df["Total_Sales"].mean()
    highest_sale = df["Total_Sales"].max()
    lowest_sale = df["Total_Sales"].min()

    print("\n" + "=" * 50)
    print("SALES ANALYSIS")
    print("=" * 50)

    print(f"Total Revenue: {total_revenue:,.2f}")
    print(f"Average Revenue: {average_revenue:,.2f}")
    print(f"Highest Sale: {highest_sale:,.2f}")
    print(f"Lowest Sale: {lowest_sale:,.2f}")

    # Top Product
    sales_by_product = df.groupby("Product")["Total_Sales"].sum()

    print("\nSales by Product:")
    print(sales_by_product)

    # Sales by Region
    sales_by_region = df.groupby("Region")["Total_Sales"].sum()

    print("\nSales by Region:")
    print(sales_by_region)

    # =========================
    # Visualization 1
    # Bar Chart - Product Sales
    # =========================
    plt.figure(figsize=(8, 5))
    sales_by_product.plot(kind="bar")
    plt.title("Total Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("visualizations/sales_by_product.png")
    plt.show()

    # =========================
    # Visualization 2
    # Line Chart - Daily Sales Trend
    # =========================
    daily_sales = df.groupby("Date")["Total_Sales"].sum()

    plt.figure(figsize=(10, 5))
    daily_sales.plot(kind="line", marker="o")
    plt.title("Daily Sales Trend")
    plt.xlabel("Date")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("visualizations/daily_sales_trend.png")
    plt.show()

    # =========================
    # Visualization 3
    # Pie Chart - Region Distribution
    # =========================
    plt.figure(figsize=(7, 7))
    sales_by_region.plot(
        kind="pie",
        autopct="%1.1f%%"
    )
    plt.title("Sales Distribution by Region")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("visualizations/sales_by_region.png")
    plt.show()

    print("\n" + "=" * 50)
    print("CHARTS GENERATED SUCCESSFULLY")
    print("Check the 'visualizations' folder.")
    print("=" * 50)

except FileNotFoundError:
    print("Error: sales_data.csv not found in data folder.")

except KeyError as e:
    print(f"Column not found: {e}")

except Exception as e:
    print(f"Unexpected Error: {e}")