import pandas as pd
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "..", "data", "online_retail_II.xlsx")
output_path = os.path.join(script_dir, "..", "data", "retail_clean.csv")

print("Loading data...")
df1 = pd.read_excel(data_path, sheet_name="Year 2009-2010")
df2 = pd.read_excel(data_path, sheet_name="Year 2010-2011")
df = pd.concat([df1, df2], ignore_index=True)
print(f"Raw rows: {len(df):,}")

# Step 1: Drop rows with missing Customer ID
# Cannot do RFM without knowing who the customer is
df = df.dropna(subset=["Customer ID"])
print(f"After dropping missing Customer ID: {len(df):,}")

# Step 2: Remove cancellations
# Cancelled invoices start with letter C
df = df[~df["Invoice"].astype(str).str.startswith("C")]
print(f"After removing cancellations: {len(df):,}")

# Step 3: Remove negative or zero quantity
# Returns and data errors
df = df[df["Quantity"] > 0]
print(f"After removing negative quantity: {len(df):,}")

# Step 4: Remove negative or zero price
df = df[df["Price"] > 0]
print(f"After removing invalid price: {len(df):,}")

# Step 5: Convert Customer ID to integer
df["Customer ID"] = df["Customer ID"].astype(int)

# Step 6: Create TotalSpend column
# Each row = quantity × price for that item
df["TotalSpend"] = df["Quantity"] * df["Price"]

print()
print(f"Clean dataset: {len(df):,} rows")
print(f"Unique customers: {df['Customer ID'].nunique():,}")
print(f"Date range: {df['InvoiceDate'].min()} to {df['InvoiceDate'].max()}")
print(f"Total revenue: £{df['TotalSpend'].sum():,.2f}")

df.to_csv(output_path, index=False)
print(f"\nClean data saved to retail_clean.csv")