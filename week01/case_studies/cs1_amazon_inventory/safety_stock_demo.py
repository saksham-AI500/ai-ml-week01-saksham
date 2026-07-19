"""
Case Study 1 – Safety Stock Demo
=================================
Replicates Amazon-style safety stock calculation for a 3-store grocery chain.
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

np.random.seed(42)
BASE    = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = BASE

# ── Synthetic SKU demand data ───────────────────────────────
skus = {
    "Rice 1kg":      {"mean_daily": 45, "std_daily": 12, "lead_days": 3,  "price": 65},
    "Bread Loaf":    {"mean_daily": 30, "std_daily": 10, "lead_days": 2,  "price": 45},
    "Milk 1L":       {"mean_daily": 80, "std_daily": 25, "lead_days": 1,  "price": 55},
    "Cooking Oil 1L":{"mean_daily": 20, "std_daily": 6,  "lead_days": 5,  "price": 130},
    "Sugar 1kg":     {"mean_daily": 35, "std_daily": 9,  "lead_days": 4,  "price": 42},
    "Lentils 500g":  {"mean_daily": 28, "std_daily": 8,  "lead_days": 3,  "price": 90},
    "Eggs (12 pack)":{"mean_daily": 55, "std_daily": 18, "lead_days": 2,  "price": 85},
    "Tea 500g":      {"mean_daily": 15, "std_daily": 5,  "lead_days": 7,  "price": 175},
}

service_levels = {
    "90%": 1.28,
    "95%": 1.65,
    "98%": 2.05,
}

print("=" * 70)
print("CASE STUDY 1: SAFETY STOCK CALCULATOR — Amazon-Style")
print("=" * 70)
print("\nFormula: Safety Stock = Z × σ_demand × √Lead_time\n")

rows = []
for sku, params in skus.items():
    for sl_label, Z in service_levels.items():
        safety_stock = Z * params["std_daily"] * np.sqrt(params["lead_days"])
        reorder_point = params["mean_daily"] * params["lead_days"] + safety_stock
        holding_cost  = safety_stock * params["price"] * 0.25 / 365  # 25% annual holding
        rows.append({
            "SKU": sku,
            "Service Level": sl_label,
            "Mean Daily Demand": params["mean_daily"],
            "Std Dev Daily": params["std_daily"],
            "Lead Time (days)": params["lead_days"],
            "Safety Stock (units)": round(safety_stock, 0),
            "Reorder Point (units)": round(reorder_point, 0),
            "Daily Holding Cost (₹)": round(holding_cost, 2),
        })

df = pd.DataFrame(rows)
df95 = df[df["Service Level"] == "95%"].copy()

print(df95[["SKU", "Safety Stock (units)", "Reorder Point (units)",
            "Daily Holding Cost (₹)"]].to_string(index=False))

# ── Total holding cost comparison ───────────────────────────
print("\n── Holding Cost vs Service Level Trade-Off ──")
cost_by_sl = df.groupby("Service Level")["Daily Holding Cost (₹)"].sum().reset_index()
for _, row in cost_by_sl.iterrows():
    print(f"  {row['Service Level']} → Daily holding cost: ₹{row['Daily Holding Cost (₹)']:.2f}")

# ── WAPE demo ───────────────────────────────────────────────
print("\n── WAPE Demo: Forecast Accuracy ──")
days = 30
demo_sku = "Milk 1L"
actual   = np.random.normal(80, 25, days).clip(0)
forecast = actual * np.random.uniform(0.85, 1.15, days)
mape = np.mean(np.abs(actual - forecast) / actual) * 100
wape = np.sum(np.abs(actual - forecast)) / np.sum(actual) * 100
bias = np.mean(forecast - actual)
print(f"  SKU: {demo_sku}  (30 days simulated)")
print(f"  MAPE : {mape:.1f}%  {'⚠️  Acceptable (< 15%)' if mape < 15 else '❌ Too high'}")
print(f"  WAPE : {wape:.1f}%  {'⚠️  Acceptable (< 10%)' if wape < 10 else '❌ Too high'}")
print(f"  Bias : {bias:+.1f} units/day  {'(Over-forecasting)' if bias > 0 else '(Under-forecasting)'}")

# ── Plot: safety stock by service level ─────────────────────
fig, ax = plt.subplots(figsize=(12, 5))
sku_names = list(skus.keys())
x = np.arange(len(sku_names))
width = 0.25
for i, (sl_label, _) in enumerate(service_levels.items()):
    vals = df[df["Service Level"] == sl_label]["Safety Stock (units)"].values
    ax.bar(x + i*width, vals, width, label=sl_label)
ax.set_xticks(x + width)
ax.set_xticklabels(sku_names, rotation=30, ha="right", fontsize=9)
ax.set_ylabel("Safety Stock (units)")
ax.set_title("Safety Stock by SKU and Service Level", fontsize=13, fontweight="bold")
ax.legend(title="Service Level")
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, "safety_stock_chart.png"), dpi=120)
print(f"\nChart saved: safety_stock_chart.png")
print("\n✅ Case Study 1 demo complete.")
