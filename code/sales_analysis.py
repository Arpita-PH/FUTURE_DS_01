import pandas as pd

# Load the dataset
df = pd.read_csv("../data/Sample - Superstore.csv", encoding="latin1")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display summary statistics
print("\nSummary Statistics:")
print(df.describe())
# -------------------------
# 4. Check Missing Values
# -------------------------

print("\nMissing Values:")
print(df.isnull().sum())
# -------------------------
# 5. Sales by Category
# -------------------------

sales_by_category = df.groupby("Category")["Sales"].sum()

print("\nTotal Sales by Category:")
print(sales_by_category)
# -------------------------
# 6. Category Sales Chart
# -------------------------

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
sales_by_category.plot(kind="bar")

plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("../charts/sales_by_category.png")
plt.close()
# -------------------------
# 7. Monthly Sales Trend
# -------------------------

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)
# -------------------------
# 8. Monthly Sales Trend Chart
# -------------------------

plt.figure(figsize=(10, 5))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("../charts/monthly_sales_trend.png")

plt.close()
# -------------------------
# 9. Top-Selling Products
# -------------------------

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Selling Products:")
print(top_products)
# -------------------------
# 10. Top 10 Products Chart
# -------------------------

plt.figure(figsize=(10, 6))

top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig("../charts/top_10_products.png")

plt.close()
# -------------------------
# 11. Sales by Region
# -------------------------

sales_by_region = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTotal Sales by Region:")
print(sales_by_region)
# -------------------------
# 12. Regional Sales Chart
# -------------------------

plt.figure(figsize=(8, 5))

sales_by_region.plot(kind="bar")

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("../charts/sales_by_region.png")

plt.close()
