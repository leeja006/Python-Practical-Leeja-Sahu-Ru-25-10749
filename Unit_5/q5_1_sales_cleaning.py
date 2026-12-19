"""
Name: Leeja Sahu
Roll Number: Ru-25-10749
Unit: Unit 5
Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation
"""
import numpy as np
import pandas as pd

def main():
    data = {
        "Order_ID": [f"O{100+i}" for i in range(16)],
        "Date": pd.date_range("2026-11-01", periods=16, freq="D").strftime("%Y-%m-%d").tolist(),
        "Region": ["North", "South", "East", "West"] * 4,
        "Category": ["Electronics", "Books", "Apparel", "Home"] * 4,
        "Product": [f"Item_{i%6}" for i in range(16)],
        "Units_Sold": [5, 3, np.nan, 2, 4, 6, 1, np.nan, 7, 3, 5, 2, 8, 4, 3, 6],
        "Unit_Price": [500.0, 250.0, 800.0, np.nan, 450.0, 300.0, 1200.0, 600.0, 200.0, 750.0, 500.0, 900.0, 350.0, 400.0, 650.0, 550.0],
    }
    df = pd.DataFrame(data)
    # Add 2 duplicate rows
    df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("Top 5 rows via iloc:")
    print(df.iloc[:5, [0, 2, 3, 7]])
    print("\nHigh-value orders via loc:")
    print(df.loc[df["Total_Sales"] >= 2000, ["Order_ID", "Region", "Total_Sales"]])

    grouped = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
    print("\nGrouped Summary:")
    print(grouped)
    print("\nDescribe:")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

if __name__ == "__main__":
    main()
