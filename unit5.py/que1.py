import pandas as pd
import numpy as np

# Create sales dataset
data = {
    'Order_ID': range(1, 16),
    'Date': ['2026-01-01', '2026-01-02', '2026-01-03',
             '2026-01-04', '2026-01-05', '2026-01-06',
             '2026-01-07', '2026-01-08', '2026-01-09',
             '2026-01-10', '2026-01-11', '2026-01-12',
             '2026-01-13', '2026-01-14', '2026-01-15'],
    'Region': ['North', 'South', 'East', 'West', 'North',
               'South', 'East', 'West', 'North', 'South',
               'East', 'West', 'North', 'South', 'East'],
    'Category': ['Electronics', 'Clothing', 'Food', 'Electronics',
                 'Clothing', 'Food', 'Electronics', 'Clothing',
                 'Food', 'Electronics', 'Clothing', 'Food',
                 'Electronics', 'Clothing', 'Food'],
    'Product': ['Laptop', 'Shirt', 'Rice', 'Mobile', 'Jeans',
                'Wheat', 'Tablet', 'Shoes', 'Sugar', 'TV',
                'Jacket', 'Oil', 'Mouse', 'T-Shirt', 'Tea'],
    'Units_Sold': [2, 5, 10, 3, np.nan, 8, 4, 6, 12, 2,
                   5, 7, 3, 4, 9],
    'Unit_Price': [50000, 800, 50, 20000, 1200, 60, 15000,
                   2000, 45, 30000, np.nan, 150, 500,
                   700, 200]
}

df = pd.DataFrame(data)

# Add duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Data:")
print(df)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Handle missing values
df['Units_Sold'] = df['Units_Sold'].fillna(
    df['Units_Sold'].median()
)

df['Unit_Price'] = df['Unit_Price'].fillna(
    df['Unit_Price'].median()
)

# Calculate total sales
df['Total_Sales'] = df['Units_Sold'] * df['Unit_Price']

print("\nCleaned Data:")
print(df)

# Filtering using loc
print("\nSales Above 10000:")
print(df.loc[df['Total_Sales'] > 10000])

# Filtering using iloc
print("\nFirst Five Records:")
print(df.iloc[:5])

# Grouping by Region
print("\nRegion-wise Sales:")
print(df.groupby('Region')['Total_Sales'].agg(
    ['sum', 'mean', 'count']
))

# Grouping by Category
print("\nCategory-wise Sales:")
print(df.groupby('Category')['Total_Sales'].agg(
    ['sum', 'mean', 'count']
))

# Statistical description
print("\nStatistical Description:")
print(df.describe())