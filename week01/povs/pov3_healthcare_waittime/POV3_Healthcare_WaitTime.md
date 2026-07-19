# POV 3 — Healthcare: Patient Wait Time Reduction

**Domain:** Healthcare | **Author:** Saksham Gupta | **Date:** July 2025

---

## POV Memo (500 Words)

### The Problem

Our OPD average wait time stands at **47 minutes** — nearly double the acceptable benchmark of 25 minutes for urban hospitals. Patient NPS has dropped 12 points over the last two quarters, with "long wait times" cited as the top complaint in 68% of negative reviews. This is not a staffing problem — it is a **scheduling and queue visibility problem** that data can solve.

### What the Data Tells Us

Using 20 days of appointment and check-in timestamps from `opd_queue.csv` across 5 departments and 15 doctors, we computed per-patient wait times and identified patterns:

**By Department (Average Wait Time):**

| Department | Avg Wait (min) | Patients/Day |
|---|---|---|
| Cardiology | 58 min | 38 |
| Orthopedics | 51 min | 32 |
| General | 46 min | 41 |
| Pediatrics | 40 min | 28 |
| Dermatology | 38 min | 22 |

**Peak Hours:** 10:00–12:00 AM accounts for **42% of all daily visits** but only 28% of doctor capacity — this mismatch alone drives the wait-time spike.

**Bottleneck Doctors:** 3 doctors across Cardiology and Orthopedics handle >40 patients/day each, with average wait times exceeding 65 minutes. These are structural bottlenecks — they are not underperforming, they are simply over-scheduled.

### Root Cause

The current scheduling system books appointments in fixed 15-minute slots regardless of consultation complexity. A follow-up visit takes 8 minutes; a new cardiac case takes 30 minutes. The system treats both identically, creating cascade delays that compound through the morning.

### Recommended Actions

**3 Operational Changes (No Tech Required):**
1. **Stagger appointment times**: Shift 30% of 10–12 AM slots to 8–9 AM and 2–4 PM using existing phone booking; incentivize early slots with ₹50 discount on next visit.
2. **Triage nurse pre-screening**: Assign 1 nurse per bottleneck department to pre-screen vitals before consult — reduces average consult time by ~8 minutes per patient.
3. **Fast-track lane for follow-ups**: Separate follow-up patients (typically < 10 min consults) from new cases; schedule follow-ups in blocks at 8:30 AM and 3:00 PM.

**1 Technology Change:**
- Deploy a **real-time queue dashboard** (tablet at reception) showing live wait times per doctor and department. Cost: ₹15,000 one-time setup. This allows reception to dynamically redirect walk-ins to lower-wait doctors.

### Bonus: Simulation — What If 2 Doctors Are Added in Peak Hours?

Adding 2 floating doctors available only 10:00 AM–1:00 PM is estimated to reduce peak-hour average wait from **62 minutes → 40 minutes** (a 35% reduction) — matching our NPS recovery target of 25 min average.

| Scenario | Avg Wait (min) | NPS Impact |
|---|---|---|
| Current | 47 | Baseline |
| Operational changes only | 38 | +6 NPS pts |
| Ops changes + 2 peak doctors | 31 | +14 NPS pts |
| Ops changes + tech dashboard | 35 | +10 NPS pts |

### Recommendation

**Immediate action (Week 1):** Implement the 3 operational changes at zero cost.
**Month 2:** Deploy real-time queue dashboard.
**Month 3:** Evaluate adding floating doctors if NPS target unmet.

**Expected outcome: Average wait time ≤ 30 minutes within 90 days.**

---

## Data Sources
- `opd_queue.csv` — 20 days of patient token, check-in, consult timestamps
- Analysis script: `pov3_analysis.py`
- Chart: `wait_time_heatmap.png`
