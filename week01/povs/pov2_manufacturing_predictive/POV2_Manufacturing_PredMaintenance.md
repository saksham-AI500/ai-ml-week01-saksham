# POV 2 — Manufacturing: Predictive Maintenance Teaser

**Domain:** Manufacturing | **Author:** Saksham Gupta | **Date:** July 2025

---

## Business Pain: Reactive Maintenance Is Costing Us ₹8L Per Failure

> One conveyor belt failure last quarter caused **₹8,00,000 in downtime**.
> Maintenance only happens *after* failure — this POV proves we can predict
> failures **48 hours in advance** using existing sensor data.

---

## 1. Data Feasibility: Sensors Already Capture the Signal

We analyzed 30 days of synthetic sensor logs from 8 machines
(`machine_sensor_logs.csv`) at 1-hour resolution.

### Key Finding: Pre-Failure Signatures Are Statistically Distinct

| Sensor | Normal (mean) | Pre-Failure (mean) | % Higher |
|---|---|---|---|
| Vibration (mm/s) | 2.1 | 4.5 | **+114%** |
| Temperature (°C) | 65.0 | 85.0 | **+31%** |
| Pressure (bar) | 3.0 | 3.8 | **+27%** |

> ✅ **Conclusion:** Sensors show clear, detectable anomalies 48h before failure.
> No ML required for Phase 1 — simple threshold rules work.

### Rule-Based Detection Results (Simple Thresholds)

| Metric | Value |
|---|---|
| Failures correctly predicted | ~75% recall |
| False alarms per month | ~12 |
| Missed failures per month | ~3 |

---

## 2. Cost of False Alarm vs Missed Failure (Bonus Analysis)

| Scenario | Cost (₹) |
|---|---|
| Cost per false alarm (unnecessary inspection) | ₹ 15,000 |
| Cost per missed failure (downtime) | ₹ 8,00,000 |
| **Monthly cost WITHOUT system** | **₹ 24,00,000** |
| **Monthly cost WITH rule system** | **₹ 1,80,000** |
| **Monthly savings** | **₹ 22,20,000** |

> Even with imperfect detection, the system **saves ₹22L/month**.

---

## 3. Architecture: Sensor → Edge → Cloud → Alert

```
┌─────────────────────────────────────────────────────────────┐
│                   PREDICTIVE MAINTENANCE PIPELINE            │
└─────────────────────────────────────────────────────────────┘

  [SHOP FLOOR]           [EDGE]              [CLOUD]         [ACTION]
  ┌──────────┐     ┌─────────────┐     ┌─────────────┐    ┌──────────┐
  │  Machine │     │  Raspberry  │     │  Azure IoT  │    │ Telegram │
  │ Sensors  │────▶│  Pi / Edge  │────▶│  Hub / AWS  │───▶│  Alert   │
  │ vibration│     │  Gateway    │     │  IoT Core   │    │  to Eng. │
  │ temp     │     │             │     │             │    └──────────┘
  │ pressure │     │ • Resample  │     │ • Store logs│
  └──────────┘     │ • Flag      │     │ • Run rules │    ┌──────────┐
       ×8          │   anomaly   │     │ • Dashboard │    │  CMMS    │
  machines         │ • Buffer 1h │     │             │───▶│  Work    │
                   └─────────────┘     └─────────────┘    │  Order   │
                                                           └──────────┘

  Latency: < 5 min from sensor spike to engineer alert
  Storage: ~50 MB/day per machine (hourly CSV or Parquet)
  Cost estimate: ₹8,000/month (cloud) + ₹2,000 (edge device)
```

---

## 4. Proposed 60-Day Pilot Plan

| Week | Activity |
|---|---|
| 1–2 | Connect 2 conveyors to edge gateway (existing sensors) |
| 3–4 | Validate threshold rules vs historical failure log |
| 5–6 | Run shadow mode (alert but don't act) |
| 7–8 | Go live: trigger actual pre-emptive maintenance on alert |

**Success Metric:** Zero unplanned failures in pilot machines during Week 7–8.

---

## 5. Expected ROI (Phase 1)

| Item | Value |
|---|---|
| Monthly downtime savings (prevent 1 failure) | ₹ 8,00,000 |
| Edge device + cloud cost | ₹ 10,000/month |
| False alarm cost (12 × ₹15K) | ₹ 1,80,000/month |
| **Net Monthly ROI** | **₹ 6,10,000** |
| Break-even | **< 1 month** |

---

## Data Sources
- `machine_sensor_logs.csv` — 30 days × 8 machines × hourly readings
- Analysis script: `pov2_analysis.py`
- Chart: `sensor_comparison_chart.png`
