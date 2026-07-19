"""
POV 1 – Retail: Can We Reduce Stock-Outs by 15% in 30 Days?
============================================================
Analysis: Merge inventory + sales, compute stock-out events,
estimate revenue loss, sketch A/B test.
"""
import pandas as pd
import numpy as np
import os, json

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "..", "..", "data")
OUT_DIR  = BASE

# ── Load data ──────────────────────────────────────────────
sales = pd.read_csv(os.path.join(DATA_DIR, "sales_last_30d.csv"), parse_dates=["date"])

# Simulate inventory.csv from Project 2 (reorder_point, current_stock)
np.random.seed(42)
skus = sales["sku"].unique()
inventory = pd.DataFrame({
    "sku": skus,
    "current_stock": np.random.randint(0, 200, len(skus)),
    "reorder_point": np.random.randint(20, 80, len(skus)),
    "unit_price_inr": np.random.uniform(80, 800, len(skus)).round(2),
    "lead_time_days": np.random.randint(2, 10, len(skus)),
})

# ── Merge ───────────────────────────────────────────────────
df = sales.merge(inventory, on="sku", how="left")

# ── Stock-out analysis ──────────────────────────────────────
stockout_df = df[df["stockout_flag"] == 1]
total_stockout_events = len(stockout_df)
total_revenue_lost = stockout_df["revenue_lost_inr"].sum()

by_sku = (stockout_df.groupby("sku")
          .agg(events=("stockout_flag","sum"),
               revenue_lost=("revenue_lost_inr","sum"))
          .sort_values("revenue_lost", ascending=False)
          .reset_index())

top10 = by_sku.head(10)

by_store = (stockout_df.groupby("store")
            .agg(events=("stockout_flag","sum"),
                 revenue_lost=("revenue_lost_inr","sum"))
            .reset_index())

# ── ROI Estimate ────────────────────────────────────────────
baseline_loss_monthly = total_revenue_lost
target_reduction = 0.15
expected_savings  = baseline_loss_monthly * target_reduction
intervention_cost = 25_000   # INR (rule-based reorder policy change)
roi_30d = ((expected_savings - intervention_cost) / intervention_cost) * 100

roi_table = {
    "Baseline Monthly Revenue Lost (₹)": round(baseline_loss_monthly, 2),
    "Target Reduction (%)": 15,
    "Expected Monthly Savings (₹)": round(expected_savings, 2),
    "Intervention Cost (₹)": intervention_cost,
    "30-Day ROI (%)": round(roi_30d, 1),
    "Break-even Days": round(intervention_cost / (expected_savings / 30), 1),
}

# ── A/B Test sketch ─────────────────────────────────────────
ab_sketch = {
    "control_stores":     ["STORE_A", "STORE_B"],
    "treatment_stores":   ["STORE_C", "STORE_D", "STORE_E"],
    "change":             "Apply dynamic reorder policy: trigger reorder when stock < 1.5x reorder_point",
    "duration_days":      30,
    "success_metric":     "stock-out rate reduction >= 15%",
    "kill_criteria":      "If treatment stores show < 5% reduction by day 15, halt experiment",
    "measurement":        "Daily stockout_flag per SKU per store",
}

# ── Print results ───────────────────────────────────────────
print("=" * 60)
print("POV 1: RETAIL STOCK-OUT ANALYSIS RESULTS")
print("=" * 60)
print(f"\nTotal stock-out events (30 days): {total_stockout_events}")
print(f"Total revenue lost:              ₹{total_revenue_lost:,.2f}")
print(f"\nTop 10 SKUs by revenue lost:")
print(top10.to_string(index=False))
print(f"\nBy Store:")
print(by_store.to_string(index=False))
print(f"\n{'─'*40}")
print("ROI ESTIMATE TABLE")
print('─'*40)
for k, v in roi_table.items():
    print(f"  {k:<40} {v}")
print(f"\nA/B TEST SKETCH:")
for k, v in ab_sketch.items():
    print(f"  {k}: {v}")
print("\n✅ Analysis complete.")

# ── Save outputs ────────────────────────────────────────────
top10.to_csv(os.path.join(OUT_DIR, "roi_estimate_table.csv"), index=False)
with open(os.path.join(OUT_DIR, "roi_summary.json"), "w") as f:
    json.dump(roi_table, f, indent=2)
print("Saved: roi_estimate_table.csv, roi_summary.json")
