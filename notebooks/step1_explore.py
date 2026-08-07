import pandas as pd
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "..", "data", "online_retail_II.xlsx")

print("Loading Excel file — may take 60 seconds...")

df1 = pd.read_excel(data_path, sheet_name="Year 2009-2010")
df2 = pd.read_excel(data_path, sheet_name="Year 2010-2011")

df = pd.concat([df1, df2], ignore_index=True)

print(f"Total rows: {df.shape[0]:,}")
print(f"Total columns: {df.shape[1]}")
print()
print("Column names and types:")
print(df.dtypes)
print()
print("First 5 rows:")
print(df.head())
print()
print("Missing values:")
print(df.isnull().sum())
print()
print("Basic statistics:")
print(df.describe())