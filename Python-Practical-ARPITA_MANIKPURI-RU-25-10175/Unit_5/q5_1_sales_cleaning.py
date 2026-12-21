# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

rows = [
    ("O001", "2026-01-05", "North", "Electronics", "Laptop",   2, 55000),
    ("O002", "2026-01-07", "South", "Grocery",     "Rice 5kg", 10, 450),
    ("O003", "2026-01-09", "East",  "Stationery",  "Notebook", np.nan, 60),
    ("O004", "2026-01-12", "North", "Electronics", "Mouse",    5, np.nan),
    ("O005", "2026-01-15", "West",  np.nan,        "Oil 1L",   8, 160),
    ("O006", "2026-01-18", "South", "Electronics", "Headphones", 3, 1499),
    ("O007", "2026-01-20", "East",  "Grocery",     "Dal 1kg",  np.nan, 140),
    ("O008", "2026-01-22", "West",  "Stationery",  "Pen Pack", 12, 90),
    ("O009", "2026-02-01", "North", "Grocery",     "Sugar 1kg", 6, 48),
    ("O010", "2026-02-03", np.nan,  "Electronics", "Tablet",   1, 18000),
    ("O011", "2026-02-06", "South", "Stationery",  "Diary",    4, 120),
    ("O012", "2026-02-08", "East",  "Electronics", "Charger",  7, 499),
    ("O013", "2026-02-10", "West",  "Grocery",     "Tea 500g", 5, np.nan),
    ("O014", "2026-02-14", "North", "Stationery",  "Pen Pack", 9, 90),
    ("O015", "2026-02-18", "South", "Electronics", "Mouse",    4, 899),
    ("O016", "2026-02-20", "East",  "Grocery",     "Rice 5kg", 3, 450),
]
df = pd.DataFrame(rows, columns=["Order_ID", "Date", "Region", "Category",
                                 "Product", "Units_Sold", "Unit_Price"])
# Add 2 intentional duplicate rows
df = pd.concat([df, df.iloc[[2, 9]]], ignore_index=True)
print("Raw shape:", df.shape, "| Missing values:\n", df.isna().sum(), sep="")

# 1. Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)

# 2. Impute missing values: median for numeric, mode for categorical
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])
df["Date"] = pd.to_datetime(df["Date"])

# 3. Total_Sales via Series arithmetic and index alignment
units = df.set_index("Order_ID")["Units_Sold"]
prices = df.set_index("Order_ID")["Unit_Price"]
total = units * prices                       # aligned on Order_ID
df["Total_Sales"] = df["Order_ID"].map(total)

# 4. Filtering with loc / iloc
big_orders = df.loc[df["Total_Sales"] > 50000, ["Order_ID", "Product", "Total_Sales"]]
print("\nOrders with Total_Sales > 50,000:\n", big_orders, sep="")
print("\nFirst 3 rows via iloc:\n", df.iloc[:3, :5], sep="")

# 5. Grouped summaries
summary = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
print("\nGrouped by Region and Category:\n", summary.round(2), sep="")
print("\nDescribe():\n", df["Total_Sales"].describe().round(2), sep="")
