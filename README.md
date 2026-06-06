# E-Commerce Sales Analysis Project

## Project Overview

### Goal

The goal of this project is to analyze e-commerce sales data and generate meaningful business insights using Python, Pandas, and Matplotlib.

### Objectives

* Load and clean sales data
* Analyze sales performance
* Identify top-selling products
* Analyze sales by region
* Visualize trends using charts
* Generate actionable business insights

---

## Dataset Information

Dataset: sales_data.csv

Features:

* Date
* Product
* Quantity
* Price
* Customer_ID
* Region
* Total_Sales

Dataset Size:

* Rows: 100
* Columns: 7

---

## Setup Instructions

### Prerequisites

Install Python 3.10 or above.

### Install Dependencies

```bash
pip install pandas matplotlib
```

Or:

```bash
pip install -r requirements.txt
```

### Run Project

```bash
python main.py
```

---

## Project Structure

Ecommerce-Sales-Analysis/

├── data/

│ └── sales_data.csv

├── visualizations/

│ ├── sales_by_product.png

│ ├── daily_sales_trend.png

│ └── sales_by_region.png

├── report/

│ └── Project_Report.md

├── main.py

├── README.md

└── requirements.txt

---

## Code Structure

### Data Loading

* Reads CSV using Pandas
* Handles file-not-found errors

### Data Cleaning

* Missing value checks
* Date conversion
* Duplicate removal

### Analysis

* Total Revenue
* Average Revenue
* Product-wise Sales
* Region-wise Sales

### Visualization

* Bar Chart
* Line Chart
* Pie Chart

---

## Technical Details

### Libraries Used

1. Pandas

   * Data loading
   * Data cleaning
   * Data analysis

2. Matplotlib

   * Chart creation
   * Data visualization

### Algorithms Used

#### GroupBy Aggregation

Used to calculate:

* Sales by Product
* Sales by Region
* Daily Sales Trends

Example:

```python
sales_by_product = df.groupby("Product")["Total_Sales"].sum()
```

### Architecture

CSV Dataset

↓

Pandas Data Processing

↓

Analysis Engine

↓

Matplotlib Visualizations

↓

Business Insights

---

## Visual Documentation

Include screenshots of:

1. Terminal Output
2. Sales by Product Bar Chart
3. Daily Sales Trend Line Chart
4. Sales by Region Pie Chart
5. Project Folder Structure

Store screenshots inside a folder named:

screenshots/

---

## Testing Evidence

### Test Case 1

Input:
Valid sales_data.csv

Expected:
Dataset loads successfully

Result:
PASS

### Test Case 2

Input:
Missing CSV file

Expected:
Display File Not Found Error

Result:
PASS

### Test Case 3

Input:
Dataset with duplicate records

Expected:
Duplicates removed

Result:
PASS

### Test Case 4

Input:
Dataset with missing values

Expected:
Missing values detected

Result:
PASS

---

## Key Findings

### Revenue Analysis

Total Revenue:
₹12,365,048

Average Revenue:
₹123,650.48

Highest Sale:
₹373,932

Lowest Sale:
₹6,540

### Top Products

1. Laptop
2. Tablet
3. Phone

### Top Regions

1. North
2. South
3. East
4. West

---

## Conclusion

The project successfully analyzed e-commerce sales data and generated valuable business insights. Data visualization helped identify sales trends, product performance, and regional contributions. The findings can support better business decisions and future sales strategies.
