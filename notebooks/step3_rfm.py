import pandas as pd
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "..", "data", "retail_clean.csv")
output_path = os.path.join(script_dir, "..", "data", "rfm_scores.csv")

df = pd.read_csv(data_path, parse_dates=["InvoiceDate"])

# Reference date = one day after last transaction
# This represents "today" for recency calculation
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)
print(f"Reference date: {reference_date.date()}")

# Calculate RFM metrics per customer
rfm = df.groupby("Customer ID").agg(
    Recency=("InvoiceDate", lambda x: (reference_date - x.max()).days),
    Frequency=("Invoice", "nunique"),
    Monetary=("TotalSpend", "sum")
).reset_index()

print(f"Customers: {len(rfm):,}")
print()
print("RFM summary statistics:")
print(rfm[["Recency", "Frequency", "Monetary"]].describe().round(2))

# Assign scores 1-4 using quartiles
# For Recency: lower days = better = higher score (reverse)
# For Frequency and Monetary: higher = better = higher score

rfm["R_Score"] = pd.qcut(rfm["Recency"], q=4,
                          labels=[4, 3, 2, 1])

rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"),
                          q=4, labels=[1, 2, 3, 4])

rfm["M_Score"] = pd.qcut(rfm["Monetary"].rank(method="first"),
                          q=4, labels=[1, 2, 3, 4])

# Convert scores to integers
rfm["R_Score"] = rfm["R_Score"].astype(int)
rfm["F_Score"] = rfm["F_Score"].astype(int)
rfm["M_Score"] = rfm["M_Score"].astype(int)

# Total RFM score = sum of all three scores
# Range: 3 (worst) to 12 (best)
rfm["RFM_Score"] = rfm["R_Score"] + rfm["F_Score"] + rfm["M_Score"]

# Assign customer segments based on RFM score
def assign_segment(score):
    if score >= 10:
        return "Champions"
    elif score >= 7:
        return "Loyal"
    elif score >= 4:
        return "At Risk"
    else:
        return "Lost"

rfm["Segment"] = rfm["RFM_Score"].apply(assign_segment)

print()
print("Customer segments:")
segment_counts = rfm["Segment"].value_counts()
for segment, count in segment_counts.items():
    pct = count / len(rfm) * 100
    print(f"  {segment:<15} {count:>5} customers ({pct:.1f}%)")

print()
print("Average RFM by segment:")
print(rfm.groupby("Segment")[
    ["Recency", "Frequency", "Monetary"]
].mean().round(1))

rfm.to_csv(output_path, index=False)
print(f"\nRFM scores saved to rfm_scores.csv")