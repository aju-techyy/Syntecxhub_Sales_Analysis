import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import os
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings("ignore")

# ── output folder ──────────────────────────────────────────────────────────────
os.makedirs("outputs", exist_ok=True)

# ── 1. generate synthetic retail dataset ───────────────────────────────────────
np.random.seed(42)

n = 1200
products    = ["Laptop", "Smartphone", "Headphones", "Tablet", "Smartwatch",
               "Keyboard", "Monitor", "Mouse", "Webcam", "Speaker"]
categories  = {"Laptop": "Computers", "Smartphone": "Mobile", "Headphones": "Audio",
               "Tablet": "Mobile", "Smartwatch": "Wearables", "Keyboard": "Computers",
               "Monitor": "Computers", "Mouse": "Computers", "Webcam": "Accessories",
               "Speaker": "Audio"}
regions     = ["North", "South", "East", "West", "Central"]
prices      = {"Laptop": 950, "Smartphone": 700, "Headphones": 120, "Tablet": 450,
               "Smartwatch": 250, "Keyboard": 80, "Monitor": 350, "Mouse": 40,
               "Webcam": 90, "Speaker": 130}

start_date = datetime(2023, 1, 1)
dates      = [start_date + timedelta(days=int(d)) for d in np.random.randint(0, 365, n)]

product_col  = np.random.choice(products, n, p=[0.15, 0.18, 0.10, 0.12, 0.08,
                                                  0.09, 0.10, 0.07, 0.06, 0.05])
quantity_col = np.random.randint(1, 6, n)
region_col   = np.random.choice(regions, n)
price_col    = np.array([prices[p] * np.random.uniform(0.9, 1.1) for p in product_col])
revenue_col  = price_col * quantity_col
category_col = [categories[p] for p in product_col]

df = pd.DataFrame({
    "date":     dates,
    "product":  product_col,
    "category": category_col,
    "region":   region_col,
    "quantity": quantity_col,
    "unit_price": price_col.round(2),
    "revenue":  revenue_col.round(2)
})
df["month"]   = df["date"].apply(lambda d: d.month)
df["month_name"] = df["date"].apply(lambda d: d.strftime("%b"))
df.sort_values("date", inplace=True)
df.reset_index(drop=True, inplace=True)

print(f"dataset shape: {df.shape}")
print(df.head())

# ── 2. KPIs ────────────────────────────────────────────────────────────────────
total_revenue    = df["revenue"].sum()
total_orders     = len(df)
avg_order_value  = df["revenue"].mean()
top_product      = df.groupby("product")["revenue"].sum().idxmax()
top_region       = df.groupby("region")["revenue"].sum().idxmax()

print("\n── KPIs ──────────────────────────────────────────────────")
print(f"  total revenue     : ${total_revenue:,.2f}")
print(f"  total orders      : {total_orders}")
print(f"  avg order value   : ${avg_order_value:,.2f}")
print(f"  top product       : {top_product}")
print(f"  top region        : {top_region}")

# ── 3. aggregations ────────────────────────────────────────────────────────────
monthly_rev   = df.groupby("month")["revenue"].sum().reset_index().sort_values("month")
product_rev   = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
region_rev    = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
category_rev  = df.groupby("category")["revenue"].sum().sort_values(ascending=False)

month_labels = ["Jan","Feb","Mar","Apr","May","Jun",
                "Jul","Aug","Sep","Oct","Nov","Dec"]
monthly_rev["label"] = monthly_rev["month"].apply(lambda m: month_labels[m-1])

# ── 4. visualisations ──────────────────────────────────────────────────────────
sns.set_style("whitegrid")
palette = sns.color_palette("Blues_d", 10)

# 4a. monthly revenue trend
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(monthly_rev["label"], monthly_rev["revenue"] / 1000,
        marker="o", color="#2a6db5", linewidth=2, markersize=6)
ax.fill_between(range(len(monthly_rev)), monthly_rev["revenue"] / 1000,
                alpha=0.15, color="#2a6db5")
ax.set_xticks(range(len(monthly_rev)))
ax.set_xticklabels(monthly_rev["label"])
ax.set_title("monthly revenue trend (2023)", fontsize=13)
ax.set_xlabel("month")
ax.set_ylabel("revenue ($k)")
plt.tight_layout()
plt.savefig("outputs/monthly_trend.png", dpi=150)
plt.close()
print("saved: outputs/monthly_trend.png")

# 4b. top products by revenue
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.barh(product_rev.index[::-1], product_rev.values[::-1] / 1000,
               color=sns.color_palette("Blues_d", len(product_rev)))
ax.set_title("revenue by product", fontsize=13)
ax.set_xlabel("revenue ($k)")
for bar, val in zip(bars, product_rev.values[::-1] / 1000):
    ax.text(val + 0.5, bar.get_y() + bar.get_height() / 2,
            f"${val:.1f}k", va="center", fontsize=8)
plt.tight_layout()
plt.savefig("outputs/top_products.png", dpi=150)
plt.close()
print("saved: outputs/top_products.png")

# 4c. revenue by region
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(region_rev.index, region_rev.values / 1000,
       color=sns.color_palette("Blues_d", len(region_rev)))
ax.set_title("revenue by region", fontsize=13)
ax.set_ylabel("revenue ($k)")
ax.set_xlabel("region")
for i, val in enumerate(region_rev.values / 1000):
    ax.text(i, val + 0.3, f"${val:.1f}k", ha="center", fontsize=8)
plt.tight_layout()
plt.savefig("outputs/region_revenue.png", dpi=150)
plt.close()
print("saved: outputs/region_revenue.png")

# 4d. category revenue pie
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(category_rev.values, labels=category_rev.index,
       autopct="%1.1f%%", colors=sns.color_palette("Blues_d", len(category_rev)),
       startangle=140)
ax.set_title("revenue share by category", fontsize=13)
plt.tight_layout()
plt.savefig("outputs/category_pie.png", dpi=150)
plt.close()
print("saved: outputs/category_pie.png")

# ── 5. one-page summary report ────────────────────────────────────────────────
fig = plt.figure(figsize=(14, 10))
fig.patch.set_facecolor("#f4f6fb")
gs  = gridspec.GridSpec(3, 2, figure=fig, hspace=0.55, wspace=0.35)

# title & KPI bar at top
ax_title = fig.add_subplot(gs[0, :])
ax_title.set_facecolor("#2a6db5")
ax_title.set_xlim(0, 1)
ax_title.set_ylim(0, 1)
ax_title.axis("off")
ax_title.text(0.5, 0.75, "Sales Analysis — One-Page Summary",
              ha="center", va="center", fontsize=16, color="white", fontweight="bold")
kpi_text = (f"Total Revenue: ${total_revenue:,.0f}   |   "
            f"Orders: {total_orders}   |   "
            f"Avg Order Value: ${avg_order_value:,.0f}   |   "
            f"Top Product: {top_product}   |   "
            f"Top Region: {top_region}")
ax_title.text(0.5, 0.3, kpi_text,
              ha="center", va="center", fontsize=9, color="#d0e8ff")

# monthly trend
ax1 = fig.add_subplot(gs[1, :])
ax1.set_facecolor("white")
ax1.plot(monthly_rev["label"], monthly_rev["revenue"] / 1000,
         marker="o", color="#2a6db5", linewidth=2, markersize=5)
ax1.fill_between(range(len(monthly_rev)), monthly_rev["revenue"] / 1000,
                 alpha=0.12, color="#2a6db5")
ax1.set_xticks(range(len(monthly_rev)))
ax1.set_xticklabels(monthly_rev["label"], fontsize=8)
ax1.set_title("monthly revenue trend ($k)", fontsize=10)
ax1.set_ylabel("$k")

# top products bar
ax2 = fig.add_subplot(gs[2, 0])
ax2.set_facecolor("white")
ax2.barh(product_rev.index[:5][::-1], product_rev.values[:5][::-1] / 1000,
         color=sns.color_palette("Blues_d", 5))
ax2.set_title("top 5 products ($k)", fontsize=10)
ax2.set_xlabel("$k")

# region bar
ax3 = fig.add_subplot(gs[2, 1])
ax3.set_facecolor("white")
ax3.bar(region_rev.index, region_rev.values / 1000,
        color=sns.color_palette("Blues_d", len(region_rev)))
ax3.set_title("revenue by region ($k)", fontsize=10)
ax3.set_ylabel("$k")
ax3.tick_params(axis="x", labelsize=8)

plt.suptitle("", y=0)
plt.savefig("outputs/sales_summary_report.png", dpi=150, bbox_inches="tight")
plt.close()
print("saved: outputs/sales_summary_report.png")

# ── 6. recommendations ────────────────────────────────────────────────────────
print("\n── Recommendations ───────────────────────────────────────")
best_month  = monthly_rev.loc[monthly_rev["revenue"].idxmax(), "label"]
worst_month = monthly_rev.loc[monthly_rev["revenue"].idxmin(), "label"]
bottom_prod = product_rev.index[-1]

print(f"  1. peak sales in {best_month} — plan inventory and marketing campaigns around this period.")
print(f"  2. {top_region} leads in revenue — consider expanding logistics or promotions there.")
print(f"  3. {bottom_prod} has the lowest revenue — review pricing or bundle it with top sellers.")
print(f"  4. {top_product} is the top earner — prioritise stock and upsell opportunities.")
print(f"  5. {worst_month} shows a dip — investigate and target with off-season discounts.")

print("\nall outputs saved in the outputs/ folder.")