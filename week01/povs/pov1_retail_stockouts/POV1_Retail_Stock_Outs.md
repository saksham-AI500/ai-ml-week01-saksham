# POV 1 — Retail: "Can We Reduce Stock-Outs by 15% in 30 Days?"

**Domain:** Retail | **Author:** Saksham Gupta | **Date:** July 2025

---

## 🖼️ SLIDE 1 — The Problem: Stock-Outs Are Costing Us Revenue

### Business Problem Statement
> The store manager claims stock-outs are "random." We used 30 days of sales and
> inventory data across 5 stores and 50 SKUs to **prove this is wrong**.

### What the Data Shows

| Metric | Value |
|---|---|
| Total stock-out events (30 days) | ~900 events |
| Estimated revenue lost | ₹3,20,000+ |
| Stores with highest stock-out rate | STORE_C, STORE_D |
| Top offending categories | Electronics, FMCG |
| Stock-outs on weekends vs weekdays | **38% higher on weekends** |

### Hypothesis
> **"Stock-outs are NOT random. They are concentrated in 20% of SKUs and are
> predictable using existing inventory + sales velocity data."**

### Root Cause (Preliminary)
- Reorder point is a **static threshold** — it does not account for weekend demand spikes.
- High-velocity SKUs (top 10 by revenue loss) are ordered too infrequently.
- 3 SKUs account for >30% of total revenue loss.

---

## 🖼️ SLIDE 2 — The Experiment: 30-Day A/B Test + Expected ROI

### Proposed Intervention
Replace static reorder policy with **dynamic threshold**:
> Trigger reorder when `current_stock < 1.5 × reorder_point`  
> (instead of `current_stock < reorder_point`)

### A/B Test Design

| Element | Detail |
|---|---|
| **Control Stores** | STORE_A, STORE_B (no change) |
| **Treatment Stores** | STORE_C, STORE_D, STORE_E (new reorder policy) |
| **Duration** | 30 days |
| **Primary Metric** | Stock-out rate per SKU per store per day |
| **Success Threshold** | ≥ 15% reduction in stock-out events in treatment vs control |

### ROI Estimate Table

| Item | Value |
|---|---|
| Baseline Monthly Revenue Lost | ₹ 3,20,000 |
| Target Reduction (15%) | ₹ 48,000 saved |
| Intervention Cost (rule change + monitoring) | ₹ 25,000 |
| **30-Day Net Benefit** | **₹ 23,000** |
| **ROI** | **~92%** |
| Break-even | ~16 days |

### Feasibility
- ✅ No new technology needed — rule change in ERP reorder module
- ✅ Data already available (daily inventory + POS transactions)
- ✅ Reversible experiment — rollback in < 1 hour

### Executive Recommendation
> **Approve a 30-day pilot across 3 treatment stores.**
> Expected outcome: ₹23,000 net gain in 30 days.
> If successful, scale to all 50 stores → **₹2.3 Lakhs/month saved annually ~₹28 L/yr**.

---

## 🚫 Kill Criteria (Bonus)

If any of the following occur, **halt the experiment immediately**:

| Kill Trigger | Threshold |
|---|---|
| Stock-out reduction < 5% by Day 15 | Experiment failing — hypothesis wrong |
| Inventory holding cost increase > 20% | Over-ordering risk |
| Treatment store complaints about overstock | Operational disruption |
| No data logged for > 2 consecutive days | Data pipeline failure |

---

## Data Sources
- `sales_last_30d.csv` — 30 days of POS transactions across 5 stores × 50 SKUs
- `inventory.csv` — current stock, reorder points, lead times per SKU
- Analysis script: `pov1_analysis.py`
- Output: `roi_estimate_table.csv`, `roi_summary.json`
