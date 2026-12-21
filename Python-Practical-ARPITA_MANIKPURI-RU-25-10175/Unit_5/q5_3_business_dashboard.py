# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 5 | Question: 5.3
# Executive Business Analytics Dashboard (2x2 figure)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(21)
months = pd.date_range("2026-01-01", periods=12, freq="MS").strftime("%b")
ad_spend = np.random.uniform(20, 80, 12).round(1)           # in thousands
revenue = np.random.uniform(300, 500, 12).round(1)
expenses = revenue * np.random.uniform(0.55, 0.8, 12)
profit = revenue - expenses
categories = ["Electronics", "Grocery", "Stationery", "Fashion"]
cat_sales = np.random.randint(80, 300, len(categories))
order_values = np.random.gamma(shape=2.0, scale=600, size=500)

df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses,
                   "Profit": profit, "AdSpend": ad_spend})

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Executive Business Analytics Dashboard - 2026", fontsize=18, fontweight="bold")

# (1) Line plot: monthly revenue vs expenses
ax = axes[0, 0]
ax.plot(df["Month"], df["Revenue"], marker="o", color="#2ecc71", label="Revenue")
ax.plot(df["Month"], df["Expenses"], marker="s", color="#e74c3c", label="Expenses")
ax.set_title("Monthly Revenue vs Expenses")
ax.set_ylabel("Amount (thousands)")
ax.grid(alpha=0.4)
ax.legend()

# (2) Scatter: ad spend vs profit
ax = axes[0, 1]
ax.scatter(df["AdSpend"], df["Profit"], s=80, c="#3498db", edgecolor="black", label="Months")
ax.set_title("Advertising Spend vs Profit")
ax.set_xlabel("Ad spend (thousands)")
ax.set_ylabel("Profit (thousands)")
ax.grid(alpha=0.4)
ax.legend()

# (3) Bar chart: category-wise sales
ax = axes[1, 0]
bars = ax.bar(categories, cat_sales, color=["#9b59b6", "#1abc9c", "#f39c12", "#34495e"])
ax.bar_label(bars, padding=3)
ax.set_title("Category-wise Sales")
ax.set_ylabel("Units sold")
ax.legend(bars, categories, fontsize=8)
ax.grid(axis="y", alpha=0.4)

# (4) Histogram: order value distribution
ax = axes[1, 1]
ax.hist(order_values, bins=25, color="#e67e22", edgecolor="black", label="Orders")
ax.set_title("Order Value Distribution")
ax.set_xlabel("Order value (INR)")
ax.set_ylabel("Frequency")
ax.grid(alpha=0.4)
ax.legend()

fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig("dashboard.png", dpi=200)
plt.close(fig)
print("Saved dashboard.png")
