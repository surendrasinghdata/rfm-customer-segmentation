import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "..", "data", "rfm_scores.csv")
output_dir = os.path.join(script_dir, "..", "output")

rfm = pd.read_csv(data_path)

plt.style.use("seaborn-v0_8-whitegrid")

segment_colors = {
    "Champions": "#2ecc71",
    "Loyal": "#3498db",
    "At Risk": "#e67e22",
    "Lost": "#e74c3c"
}

segment_order = ["Champions", "Loyal", "At Risk", "Lost"]

# -----------------------------------------------
# CHART 1: Customer Segment Distribution
# -----------------------------------------------

segment_counts = rfm["Segment"].value_counts()
segment_counts = segment_counts.reindex(segment_order)

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(
    segment_counts.index,
    segment_counts.values,
    color=[segment_colors[s] for s in segment_counts.index],
    edgecolor="white",
    linewidth=0.5
)

for bar, value in zip(bars, segment_counts.values):
    pct = value / len(rfm) * 100
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 20,
        f"{value:,}\n({pct:.1f}%)",
        ha="center", va="bottom",
        fontsize=11, fontweight="bold"
    )

ax.set_title(
    "Customer Segmentation by RFM Score\n"
    "Financial Services Portfolio — 5,878 Customers",
    fontsize=14, fontweight="bold"
)
ax.set_xlabel("Customer Segment", fontsize=12)
ax.set_ylabel("Number of Customers", fontsize=12)
ax.set_ylim(0, max(segment_counts.values) * 1.15)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart1_segments.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 1 saved")

# -----------------------------------------------
# CHART 2: Average RFM Metrics by Segment
# -----------------------------------------------

metrics = rfm.groupby("Segment")[
    ["Recency", "Frequency", "Monetary"]
].mean().reindex(segment_order)

fig, axes = plt.subplots(1, 3, figsize=(15, 6))

metric_names = ["Recency\n(days since last purchase)",
                "Frequency\n(number of purchases)",
                "Monetary\n(total spend £)"]

for i, (col, name) in enumerate(
        zip(["Recency", "Frequency", "Monetary"], metric_names)):
    bars = axes[i].bar(
        metrics.index,
        metrics[col],
        color=[segment_colors[s] for s in metrics.index],
        edgecolor="white"
    )
    for bar, value in zip(bars, metrics[col]):
        axes[i].text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + metrics[col].max() * 0.02,
            f"{value:.0f}",
            ha="center", va="bottom",
            fontsize=9, fontweight="bold"
        )
    axes[i].set_title(name, fontsize=11, fontweight="bold")
    axes[i].set_xticklabels(metrics.index, rotation=15)

fig.suptitle(
    "Average RFM Metrics by Customer Segment\n"
    "Champions bought recently, frequently, and spent most",
    fontsize=14, fontweight="bold", y=1.02
)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart2_rfm_metrics.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 2 saved")

# -----------------------------------------------
# CHART 3: Revenue Concentration — FIXED
# Shows BOTH customer % and revenue % side by side
# This makes the Pareto finding immediately visible
# -----------------------------------------------

segment_counts = rfm["Segment"].value_counts().reindex(segment_order)
revenue_by_segment = rfm.groupby("Segment")["Monetary"].sum().reindex(segment_order)

total_customers = len(rfm)
total_revenue = revenue_by_segment.sum()

customer_pct = (segment_counts / total_customers * 100)
revenue_pct = (revenue_by_segment / total_revenue * 100)

x = range(len(segment_order))
width = 0.35

fig, ax = plt.subplots(figsize=(12, 7))

bars1 = ax.bar(
    [i - width/2 for i in x],
    customer_pct.values,
    width,
    label="% of Customers",
    color=[segment_colors[s] for s in segment_order],
    alpha=0.6,
    edgecolor="white"
)

bars2 = ax.bar(
    [i + width/2 for i in x],
    revenue_pct.values,
    width,
    label="% of Revenue",
    color=[segment_colors[s] for s in segment_order],
    alpha=1.0,
    edgecolor="white"
)

for bar, value in zip(bars1, customer_pct.values):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.5,
        f"{value:.1f}%",
        ha="center", va="bottom",
        fontsize=9, fontweight="bold", color="gray"
    )

for bar, value in zip(bars2, revenue_pct.values):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.5,
        f"{value:.1f}%",
        ha="center", va="bottom",
        fontsize=9, fontweight="bold"
    )

ax.set_title(
    "Customer Share vs Revenue Share by Segment\n"
    "Champions = 29.6% of customers but 80.8% of revenue",
    fontsize=14, fontweight="bold"
)
ax.set_xlabel("Segment", fontsize=12)
ax.set_ylabel("Percentage (%)", fontsize=12)
ax.set_xticks(list(x))
ax.set_xticklabels(segment_order, fontsize=11)
ax.legend(fontsize=11)
ax.set_ylim(0, 95)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart3_revenue.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 3 saved")
print("Chart 3 saved")

# -----------------------------------------------
# CHART 4: Recency vs Monetary Scatter
# -----------------------------------------------

fig, ax = plt.subplots(figsize=(12, 7))

for segment in segment_order:
    mask = rfm["Segment"] == segment
    subset = rfm[mask]
    # Cap monetary at 50000 for visibility
    monetary_capped = subset["Monetary"].clip(upper=50000)
    ax.scatter(
        subset["Recency"],
        monetary_capped,
        c=segment_colors[segment],
        label=segment,
        alpha=0.4,
        s=20
    )

ax.set_title(
    "Recency vs Monetary Value by Customer Segment\n"
    "Champions cluster top-left: recent buyers with high spend",
    fontsize=14, fontweight="bold"
)
ax.set_xlabel("Recency (days since last purchase)", fontsize=12)
ax.set_ylabel("Total Spend £ (capped at £50,000)", fontsize=12)
ax.legend(fontsize=11)
ax.yaxis.set_major_formatter(
    mticker.FuncFormatter(lambda x, p: f"£{x:,.0f}"))

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart4_scatter.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 4 saved")

# -----------------------------------------------
# CHART 5: RFM Score Distribution
# -----------------------------------------------

fig, ax = plt.subplots(figsize=(12, 6))

rfm_counts = rfm["RFM_Score"].value_counts().sort_index()

colors_by_score = []
for score in rfm_counts.index:
    if score >= 10:
        colors_by_score.append(segment_colors["Champions"])
    elif score >= 7:
        colors_by_score.append(segment_colors["Loyal"])
    elif score >= 4:
        colors_by_score.append(segment_colors["At Risk"])
    else:
        colors_by_score.append(segment_colors["Lost"])

bars = ax.bar(rfm_counts.index, rfm_counts.values,
              color=colors_by_score, edgecolor="white")

ax.axvline(x=9.5, color="black", linestyle="--",
           linewidth=1, alpha=0.5)
ax.axvline(x=6.5, color="black", linestyle="--",
           linewidth=1, alpha=0.5)
ax.axvline(x=3.5, color="black", linestyle="--",
           linewidth=1, alpha=0.5)

ax.text(11, rfm_counts.max() * 0.9, "Champions",
        color=segment_colors["Champions"],
        fontweight="bold", fontsize=10)
ax.text(7.5, rfm_counts.max() * 0.9, "Loyal",
        color=segment_colors["Loyal"],
        fontweight="bold", fontsize=10)
ax.text(4.5, rfm_counts.max() * 0.9, "At Risk",
        color=segment_colors["At Risk"],
        fontweight="bold", fontsize=10)
ax.text(3, rfm_counts.max() * 0.9, "Lost",
        color=segment_colors["Lost"],
        fontweight="bold", fontsize=10)

ax.set_title(
    "RFM Score Distribution (3-12)\n"
    "Score = Recency + Frequency + Monetary (each scored 1-4)",
    fontsize=14, fontweight="bold"
)
ax.set_xlabel("RFM Score", fontsize=12)
ax.set_ylabel("Number of Customers", fontsize=12)
ax.set_xticks(range(3, 13))

plt.tight_layout()
plt.savefig(os.path.join(output_dir, "chart5_rfm_distribution.png"),
            dpi=150, bbox_inches="tight")
plt.close()
print("Chart 5 saved")

print("\nAll charts saved to output/")