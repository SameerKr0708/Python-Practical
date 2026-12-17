# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question    : 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

# ---------- 1. Create raw data (NaN values + 2 duplicate rows) ----------
data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015],
    "Date": pd.date_range("2026-11-01", periods=15, freq="2D"),
    "Region": ["North", "South", "East", "West", "North", "South", np.nan, "West", "North", "East",
               "South", "West", "East", "North", "South"],
    "Category": ["Electronics", "Furniture", "Clothing", "Electronics", "Clothing", "Electronics", "Furniture",
                 "Clothing", np.nan, "Electronics", "Furniture", "Clothing", "Electronics", "Furniture", "Clothing"],
    "Product": ["Laptop", "Chair", "Jacket", "Phone", "T-Shirt", "Tablet", "Desk", "Jeans", "Phone", "Laptop",
                "Sofa", "Jacket", "Phone", "Chair", "T-Shirt"],
    "Units_Sold": [3, 10, 25, 8, np.nan, 6, 4, 18, 7, 2, 3, np.nan, 9, 12, 30],
    "Unit_Price": [55000, 3500, 2200, 25000, 600, np.nan, 12000, 1800, 25000, 55000, 28000, 2200, 25000, 3500, np.nan],
}
raw = pd.DataFrame(data)
raw = pd.concat([raw, raw.iloc[[2]], raw.iloc[[7]]], ignore_index=True)  # 2 duplicate rows
print("RAW DATA (with NaN and duplicates):\n", raw, "\n")
print("Missing values per column:\n", raw.isna().sum(), "\n")
print("Duplicate rows:", raw.duplicated().sum(), "\n")

# ---------- 2. Clean ----------
df = raw.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
for col in ("Region", "Category"):
    df[col] = df[col].fillna(df[col].mode()[0])

# ---------- 3. Series arithmetic ----------
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("CLEANED DATA:\n", df, "\n")

# ---------- 4. loc / iloc filtering ----------
print("loc  - high-value orders (Total_Sales > 100000):\n",
      df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Region", "Product", "Total_Sales"]], "\n")
print("loc  - Electronics orders in North/East:\n",
      df.loc[(df["Category"] == "Electronics") & (df["Region"].isin(["North", "East"])),
             ["Order_ID", "Region", "Product", "Total_Sales"]], "\n")
print("iloc - first 5 rows, columns 0-4:\n", df.iloc[:5, :5], "\n")

# ---------- 5. Grouped summaries ----------
by_region = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"])
by_category = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"])
print("Sales by Region:\n", by_region.round(2), "\n")
print("Sales by Category:\n", by_category.round(2), "\n")
print("Region x Category (sum):\n", df.pivot_table(index="Region", columns="Category",
                                                   values="Total_Sales", aggfunc="sum", fill_value=0), "\n")
print("describe():\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

# ---------- 6. Save outputs ----------
df.to_csv(os.path.join(BASE, "sales_cleaned.csv"), index=False)
by_region.to_csv(os.path.join(BASE, "sales_by_region.csv"))
by_category.to_csv(os.path.join(BASE, "sales_by_category.csv"))
print("\nSaved: sales_cleaned.csv, sales_by_region.csv, sales_by_category.csv")
