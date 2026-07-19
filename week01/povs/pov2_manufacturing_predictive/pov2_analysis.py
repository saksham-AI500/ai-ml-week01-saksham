"""
POV 2 – Manufacturing: Predictive Maintenance Feasibility
==========================================================
Analysis: Resample hourly sensor data, flag anomaly thresholds,
compare vibration/temperature before failure vs normal using simple stats.
"""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

BASE    = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "..", "..", "data")
OUT_DIR  = BASE

# ── Load data ──────────────────────────────────────────────
df = pd.read_csv(os.path.join(DATA_DIR, "machine_sensor_logs.csv"),
                 parse_dates=["timestamp"])

print("=" * 60)
print("POV 2: MANUFACTURING PREDICTIVE MAINTENANCE")
print("=" * 60)

# ── Resample to hourly averages ─────────────────────────────
df.set_index("timestamp", inplace=True)
hourly = (df.groupby("machine_id")
           .resample("1h")
           .agg({"vibration_mm_s": "mean",
                 "temperature_c": "mean",
                 "pressure_bar": "mean",
                 "failure_within_48h": "max"})
           .reset_index())
hourly.rename(columns={"level_1": "timestamp"}, inplace=True)

# ── Anomaly thresholds ──────────────────────────────────────
VIB_THRESHOLD  = hourly["vibration_mm_s"].mean() + 2 * hourly["vibration_mm_s"].std()
TEMP_THRESHOLD = hourly["temperature_c"].mean()  + 2 * hourly["temperature_c"].std()

hourly["vib_anomaly"]  = (hourly["vibration_mm_s"] > VIB_THRESHOLD).astype(int)
hourly["temp_anomaly"] = (hourly["temperature_c"]  > TEMP_THRESHOLD).astype(int)
hourly["any_anomaly"]  = ((hourly["vib_anomaly"] + hourly["temp_anomaly"]) > 0).astype(int)

print(f"\nVibration anomaly threshold : {VIB_THRESHOLD:.3f} mm/s")
print(f"Temperature anomaly threshold: {TEMP_THRESHOLD:.1f} °C")
print(f"Total anomaly hours detected : {hourly['any_anomaly'].sum()}")

# ── Stats: Normal vs Pre-Failure ────────────────────────────
normal  = hourly[hourly["failure_within_48h"] == 0]
pre_fail = hourly[hourly["failure_within_48h"] == 1]

print("\n── Simple Statistics: Normal vs Pre-Failure ──────────")
for col in ["vibration_mm_s", "temperature_c", "pressure_bar"]:
    n_mean, n_std = normal[col].mean(), normal[col].std()
    f_mean, f_std = pre_fail[col].mean(), pre_fail[col].std()
    pct_diff = ((f_mean - n_mean) / n_mean) * 100
    print(f"\n{col}:")
    print(f"  Normal    → mean={n_mean:.3f}  std={n_std:.3f}")
    print(f"  Pre-fail  → mean={f_mean:.3f}  std={f_std:.3f}")
    print(f"  Δ change  → +{pct_diff:.1f}% above normal")

# ── Failure prediction accuracy with simple rule ────────────
predicted = hourly["vib_anomaly"] | hourly["temp_anomaly"]
actual    = hourly["failure_within_48h"]
tp = ((predicted == 1) & (actual == 1)).sum()
fp = ((predicted == 1) & (actual == 0)).sum()
fn = ((predicted == 0) & (actual == 1)).sum()
precision = tp / (tp + fp) if (tp + fp) > 0 else 0
recall    = tp / (tp + fn) if (tp + fn) > 0 else 0
print(f"\n── Rule-Based Detection Performance ──────────────────")
print(f"  True Positives  (caught failures): {tp}")
print(f"  False Positives (false alarms):    {fp}")
print(f"  False Negatives (missed failures): {fn}")
print(f"  Precision: {precision:.1%}")
print(f"  Recall   : {recall:.1%}")

# ── Cost of false alarm vs missed failure ───────────────────
cost_false_alarm   = 15_000   # INR: unnecessary inspection
cost_missed_failure = 8_00_000  # INR: full conveyor failure (₹8L)
total_cost_baseline = fn * cost_missed_failure
total_cost_rule     = fp * cost_false_alarm + fn * cost_missed_failure
print(f"\n── Cost Analysis ──────────────────────────────────────")
print(f"  Cost per false alarm        : ₹{cost_false_alarm:,}")
print(f"  Cost per missed failure     : ₹{cost_missed_failure:,}")
print(f"  Total cost (no system)      : ₹{fn*cost_missed_failure:,}")
print(f"  Total cost (with rule sys)  : ₹{total_cost_rule:,}")
print(f"  Potential savings           : ₹{(fn*cost_missed_failure - total_cost_rule):,}")

# ── Plot: Vibration comparison ──────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle("POV 2: Sensor Readings – Normal vs Pre-Failure", fontsize=14, fontweight="bold")

axes[0].boxplot([normal["vibration_mm_s"].dropna(), pre_fail["vibration_mm_s"].dropna()],
                labels=["Normal", "Pre-Failure"], patch_artist=True,
                boxprops=dict(facecolor="#4CAF50"),
                medianprops=dict(color="white", linewidth=2))
axes[0].set_title("Vibration (mm/s)")
axes[0].set_ylabel("Vibration mm/s")
axes[0].axhline(VIB_THRESHOLD, color="red", linestyle="--", label=f"Threshold={VIB_THRESHOLD:.2f}")
axes[0].legend()

axes[1].boxplot([normal["temperature_c"].dropna(), pre_fail["temperature_c"].dropna()],
                labels=["Normal", "Pre-Failure"], patch_artist=True,
                boxprops=dict(facecolor="#FF7043"),
                medianprops=dict(color="white", linewidth=2))
axes[1].set_title("Temperature (°C)")
axes[1].set_ylabel("Temperature °C")
axes[1].axhline(TEMP_THRESHOLD, color="red", linestyle="--", label=f"Threshold={TEMP_THRESHOLD:.1f}")
axes[1].legend()

plt.tight_layout()
chart_path = os.path.join(OUT_DIR, "sensor_comparison_chart.png")
plt.savefig(chart_path, dpi=120)
print(f"\nChart saved: {chart_path}")
print("\n✅ POV 2 Analysis complete.")
