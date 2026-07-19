"""
Case Study 2 – UPI Fraud Detection Rules Demo
===============================================
Demonstrates a rule-based fraud detection engine on synthetic UPI transactions.
"""
import pandas as pd
import numpy as np
import os

BASE     = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "..", "..", "data")
OUT_DIR  = BASE

# ── Load data ──────────────────────────────────────────────
df = pd.read_csv(os.path.join(DATA_DIR, "upi_txns.csv"),
                 parse_dates=["timestamp"])
df = df.sort_values(["sender_id", "timestamp"]).reset_index(drop=True)

print("=" * 65)
print("CASE STUDY 2: UPI FRAUD DETECTION — Rule Engine Demo")
print("=" * 65)
print(f"\nTotal transactions: {len(df):,}")
print(f"Actual fraud cases: {df['is_fraud'].sum():,} ({df['is_fraud'].mean():.2%})")

# ────────────────────────────────────────────────────────────
# LAYER 1: Hard Rules
# ────────────────────────────────────────────────────────────

# R1: Velocity — > 5 txns in 10 min to new beneficiary
df["velocity_fraud"] = (df["velocity_flag"] == 1) & (df["new_beneficiary"] == 1)

# R2: Large new-beneficiary transaction
df["large_new_ben_fraud"] = (df["amount_inr"] > 50_000) & (df["new_beneficiary"] == 1)

# R3: Night + large amount (11pm–6am)
df["hour"] = df["timestamp"].dt.hour
df["night_large_fraud"] = (df["amount_inr"] > 1_00_000) & (
    (df["hour"] >= 23) | (df["hour"] < 6))

# Combined hard rule flag
df["hard_rule_flag"] = (
    df["velocity_fraud"] |
    df["large_new_ben_fraud"] |
    df["night_large_fraud"]
).astype(int)

# ────────────────────────────────────────────────────────────
# LAYER 2: Soft Rules
# ────────────────────────────────────────────────────────────
df["soft_rule_flag"] = (
    (df["device_changed"] == 1) & (df["amount_inr"] > 5_000)
).astype(int)

# ────────────────────────────────────────────────────────────
# Performance Evaluation
# ────────────────────────────────────────────────────────────
def evaluate(name, predicted, actual):
    tp = ((predicted == 1) & (actual == 1)).sum()
    fp = ((predicted == 1) & (actual == 0)).sum()
    fn = ((predicted == 0) & (actual == 1)).sum()
    tn = ((predicted == 0) & (actual == 0)).sum()
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall    = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1        = 2*precision*recall / (precision+recall) if (precision+recall) > 0 else 0
    fpr       = fp / (fp + tn) if (fp + tn) > 0 else 0
    print(f"\n{'─'*50}")
    print(f"  {name}")
    print(f"{'─'*50}")
    print(f"  True Positives  (caught fraud)  : {tp:,}")
    print(f"  False Positives (false alarms)  : {fp:,}")
    print(f"  False Negatives (missed fraud)  : {fn:,}")
    print(f"  Precision : {precision:.1%}  |  Recall : {recall:.1%}  |  F1 : {f1:.1%}")
    print(f"  False Positive Rate: {fpr:.1%}")
    return {"name": name, "TP": tp, "FP": fp, "FN": fn, "Precision": precision,
            "Recall": recall, "F1": f1, "FPR": fpr}

results = []
results.append(evaluate("LAYER 1: Hard Rules Only",
                         df["hard_rule_flag"], df["is_fraud"]))
combined = ((df["hard_rule_flag"] == 1) | (df["soft_rule_flag"] == 1)).astype(int)
results.append(evaluate("LAYER 1 + 2: Hard + Soft Rules",
                         combined, df["is_fraud"]))

# ────────────────────────────────────────────────────────────
# False Positive Cost Analysis
# ────────────────────────────────────────────────────────────
print("\n── False Positive Cost Analysis ──────────────────────")
cost_per_fp = 5_000   # INR: customer service + relationship cost
cost_per_fn = 40_000  # INR: average fraud amount
for r in results:
    total_cost = r["FP"] * cost_per_fp + r["FN"] * cost_per_fn
    print(f"\n  {r['name']}")
    print(f"    Cost of false alarms  : ₹{r['FP'] * cost_per_fp:,}")
    print(f"    Cost of missed fraud  : ₹{r['FN'] * cost_per_fn:,}")
    print(f"    Total detection cost  : ₹{total_cost:,}")

# ────────────────────────────────────────────────────────────
# Save flagged transactions
# ────────────────────────────────────────────────────────────
flagged = df[df["hard_rule_flag"] == 1][
    ["txn_id","timestamp","sender_id","beneficiary_id",
     "amount_inr","velocity_fraud","large_new_ben_fraud",
     "night_large_fraud","is_fraud"]
]
flagged.to_csv(os.path.join(OUT_DIR, "flagged_transactions.csv"), index=False)
print(f"\nFlagged transactions saved: flagged_transactions.csv ({len(flagged)} rows)")
print("\n✅ Case Study 2 rules demo complete.")
