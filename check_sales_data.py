import pandas as pd

# Load Excel dataset
df = pd.read_excel("Sales_Data_500_Simple.xlsx", sheet_name="Sales Data")

# Display dataset information
print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nTotal Sales by Region:")

region_sales = df.groupby("Region")["Sales_Amount"].sum()

print(region_sales)

print("\nMonthly Sales Analysis:")

monthly_sales = df.groupby("Month")["Sales_Amount"].sum()

print(monthly_sales)

print(df.columns.tolist())
print("\nTop 5 Products by Sales:")

top_products = (
    df.groupby("Product")["Sales_Amount"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_products)
