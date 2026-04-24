# Sales Analysis

A retail sales analysis project built as part of the Syntecxhub Data Science Internship (Week 4 – Project 1).

## Overview

This project uses a synthetically generated retail dataset of 1,200 orders across 10 products, 5 regions, and 12 months to answer real business questions. It computes key KPIs, visualizes sales trends, and presents actionable recommendations.

## Features

- Generates a realistic retail dataset with products, regions, quantities, and revenue
- Computes KPIs: total revenue, total orders, average order value, top product, top region
- Monthly revenue trend chart
- Top products by revenue (horizontal bar chart)
- Revenue by region (bar chart)
- Category revenue share (pie chart)
- Exports a one-page visual summary report combining all key charts

## Project Structure

```
Sales Analysis/
    ├── sales_analysis.py      # main analysis script
    ├── requirements.txt       # python dependencies
    ├── README.md              # project documentation
    ├── .gitignore
    └── outputs/               # generated charts and summary
            ├── monthly_trend.png
            ├── top_products.png
            ├── region_revenue.png
            ├── category_pie.png
            └── sales_summary_report.png
```

## How to Run

1. Clone the repository
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the script:
   ```bash
   python sales_analysis.py
   ```
5. Check the `outputs/` folder for all generated charts and the summary report.

## KPIs Computed

| Metric | Value |
|---|---|
| Total Revenue | $1,484,441.80 |
| Total Orders | 1,200 |
| Avg Order Value | $1,237.03 |
| Top Product | Laptop |
| Top Region | East |

## Key Insights

- Laptop drives the highest revenue — prioritise stock and upsell opportunities
- East region leads in sales — expand logistics and targeted promotions there
- June is the peak month — plan campaigns and inventory around this period
- January shows a dip — consider off-season discounts to boost early-year sales
- Mouse has the lowest revenue — review pricing or bundle it with top sellers

## Dependencies

- pandas
- numpy
- matplotlib
- seaborn
