# RFM Customer Segmentation Analysis

**Tools:** Python, Pandas, Matplotlib, Seaborn
**Data:** Online Retail II Dataset - UCI Machine Learning Repository
**Transactions:** 1,067,371 raw records - 805,549 after cleaning
**Customers:** 5,878 unique customers
**Period:** December 2009 to December 2011

## Business Context

Financial services and retail companies need to understand
which customers are most valuable, which are drifting away,
and which are already lost. RFM segmentation answers this
using only transaction data.

This methodology is used by American Express, banks, and
e-commerce companies to design targeted retention programs.

## What is RFM?

- Recency: Days since last purchase. Lower is better.
- Frequency: Number of unique purchases. Higher is better.
- Monetary: Total spend. Higher is better.

Each customer scores 1-4 on each dimension using quartiles.
Total RFM score ranges from 3 to 12.

## Customer Segments

| Segment | RFM Score | Customers | Revenue Share |
|---|---|---|---|
| Champions | 10-12 | 1,738 (29.6%) | 80.8% |
| Loyal | 7-9 | 1,781 (30.3%) | 14.0% |
| At Risk | 4-6 | 1,784 (30.4%) | 4.7% |
| Lost | 3 | 575 (9.8%) | 0.6% |

## Key Findings

1. Champions generate 80.8% of revenue despite being 29.6% of customers
2. Champions bought 38 days ago on average, purchased 15 times, spent 8,244 GBP
3. At Risk customers last bought 307 days ago - intervention can recover them
4. Lost customers last bought 548 days ago - very low recovery likelihood
5. 1,784 At Risk customers represent 829,843 GBP in recoverable spend

## Business Recommendations

Champions: Protect with exclusive rewards and dedicated account management.
Loyal: Offer frequency bonuses to push toward Champion status.
At Risk: Immediate win-back campaign with time-limited personalised offer.
Lost: One reactivation email. No response in 30 days - move to suppression list.

## Data Cleaning

- Removed 243,007 rows with missing Customer ID
- Removed 18,744 cancelled invoices
- Removed 71 rows with invalid price

## Limitations

- Dataset from 2009-2011 UK retail - spending patterns have changed
- RFM does not capture product preferences or demographics
- One customer spent 608,821 GBP - likely wholesale account
- Segment boundaries are analytical choices, not ground truth

## How To Run

Download dataset from https://archive.ics.uci.edu/dataset/502/online+retail+ii
Place online_retail_II.xlsx in data/ folder

pip install pandas matplotlib seaborn openpyxl
python3 notebooks/step1_explore.py
python3 notebooks/step2_clean.py
python3 notebooks/step3_rfm.py
python3 notebooks/step4_charts.py

## Visualizations

![Customer Segments](output/chart1_segments.png)
![RFM Metrics](output/chart2_rfm_metrics.png)
![Revenue by Segment](output/chart3_revenue.png)
![Recency vs Monetary](output/chart4_scatter.png)
![RFM Score Distribution](output/chart5_rfm_distribution.png)
