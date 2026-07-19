# Week 01 — AI/ML Data Analytics Projects

**Author:** Saksham Gupta (`saksham-AI500`) | **Repo:** `ai-ml-week01-saksham` | **Date:** July 2025

---

## 📁 Repository Structure

```
week01/
├── projects/          ← 5 end-to-end data analytics projects
├── povs/              ← 3 Point-of-View (POV) business pitches
├── case_studies/      ← 2 industry case studies
├── data/              ← All synthetic datasets (no real PII)
└── README.md          ← This file
```

---

## 🏗️ Projects (5)

| # | Project | Domain | Key Deliverable |
|---|---------|--------|----------------|
| 1 | [Manufacturing Defect Rate Analyzer](./projects/Project_01_Manufacturing_Defect_Rate_Analyzer/) | Manufacturing | SQL schema, defect analysis, reports |
| 2 | [Retail Inventory Stockout Tracker](./projects/Project_02_Retail_Inventory_Stockout_Tracker/) | Retail | Inventory dashboard, stockout alerts |
| 3 | [Healthcare No-Show Predictor](./projects/Project_03_Healthcare_No_Show_Predictor/) | Healthcare | Rules engine, no-show classification |
| 4 | [Banking Transaction Category Tagger](./projects/Project_04_Banking_Transaction_Category_Tagger/) | Banking | Auto-tagging pipeline, spend analysis |
| 5 | [CRM Lead Quality Scorer](./projects/Project_05_CRM_Lead_Quality_Scorer/) | CRM / Sales | Lead scoring model, conversion analysis |

---

## 📊 POVs — Point of View Business Pitches (3)

| # | POV | Domain | Key Output |
|---|-----|--------|-----------|
| 1 | [Can We Reduce Stock-Outs by 15% in 30 Days?](./povs/pov1_retail_stockouts/POV1_Retail_Stock_Outs.md) | Retail | 2-slide deck, ROI table, A/B test design |
| 2 | [Predictive Maintenance Teaser](./povs/pov2_manufacturing_predictive/POV2_Manufacturing_PredMaintenance.md) | Manufacturing | 1-page POV, ASCII architecture, cost model |
| 3 | [Patient Wait Time Reduction](./povs/pov3_healthcare_waittime/POV3_Healthcare_WaitTime.md) | Healthcare | 500-word memo, heatmap, simulation |

### POV Analysis Scripts

| Script | What it does |
|--------|-------------|
| [pov1_analysis.py](./povs/pov1_retail_stockouts/pov1_analysis.py) | Merge inventory+sales, compute stockouts, ROI table |
| [pov2_analysis.py](./povs/pov2_manufacturing_predictive/pov2_analysis.py) | Resample sensors, anomaly flags, stats, boxplots |
| [pov3_analysis.py](./povs/pov3_healthcare_waittime/pov3_analysis.py) | Wait time calc, department/doctor breakdown, heatmap |

---

## 📚 Case Studies (2)

| # | Case Study | Domain | Key Output |
|---|-----------|--------|-----------|
| 1 | [Amazon Inventory Optimization](./case_studies/cs1_amazon_inventory/CS1_Amazon_Inventory.md) | Retail/Tech | 3-page report, gap analysis table, supply chain diagram |
| 2 | [UPI Fraud Patterns in Indian Banking](./case_studies/cs2_upi_fraud/CS2_UPI_Fraud.md) | Banking/Finance | Case study doc, detection pipeline, cost analysis |

### Case Study Demo Scripts

| Script | What it does |
|--------|-------------|
| [safety_stock_demo.py](./case_studies/cs1_amazon_inventory/safety_stock_demo.py) | Safety stock formula, WAPE demo, holding cost analysis |
| [rules_demo.py](./case_studies/cs2_upi_fraud/rules_demo.py) | Rule-based fraud detection engine, precision/recall, FP cost |

---

## 🗃️ Data (Synthetic — No Real PII)

All datasets are generated synthetically. Located in `week01/data/`.

| File | Rows | Used By |
|------|------|---------|
| `sales_last_30d.csv` | 7,500 | POV 1 (Retail) |
| `machine_sensor_logs.csv` | 5,760 | POV 2 (Manufacturing) |
| `opd_queue.csv` | ~5,000 | POV 3 (Healthcare) |
| `upi_txns.csv` | 5,000 | Case Study 2 (Banking) |

Generate all data by running:
```bash
cd week01
python ../generate_all_data.py
```

---

## ▶️ How to Run

### Prerequisites
```bash
pip install pandas numpy matplotlib
```

### Generate Data
```bash
python generate_all_data.py
```

### Run POV Analyses
```bash
python week01/povs/pov1_retail_stockouts/pov1_analysis.py
python week01/povs/pov2_manufacturing_predictive/pov2_analysis.py
python week01/povs/pov3_healthcare_waittime/pov3_analysis.py
```

### Run Case Study Demos
```bash
python week01/case_studies/cs1_amazon_inventory/safety_stock_demo.py
python week01/case_studies/cs2_upi_fraud/rules_demo.py
```

---

## 📋 Evaluation Summary

| Deliverable | Criteria Met |
|-------------|-------------|
| POV 1: Clear hypothesis | ✅ Stock-outs are NOT random — 20% of SKUs cause 80% of losses |
| POV 1: Data-backed loss estimate | ✅ ₹3.2L/month estimated loss with ROI table |
| POV 1: Feasible experiment | ✅ 30-day A/B test across 5 stores designed |
| POV 1: Kill criteria | ✅ 4 kill triggers defined |
| POV 2: Business pain quantified | ✅ ₹8L downtime per failure |
| POV 2: Data feasibility | ✅ Sensor anomalies detected 48h before failure |
| POV 2: Architecture | ✅ ASCII sensor→edge→cloud→alert diagram |
| POV 2: False alarm cost | ✅ ₹15K per alarm vs ₹8L per missed failure |
| POV 3: Wait-time calculation | ✅ Per-patient wait time from check-in + consult timestamps |
| POV 3: Bottleneck insight | ✅ Cardiology/Orthopedics top bottlenecks |
| POV 3: Recommendations | ✅ 3 operational + 1 tech change |
| POV 3: Peak doctor simulation | ✅ 35% wait reduction with 2 added peak-hour doctors |
| CS 1: Research depth | ✅ Amazon data sources, WAPE, MAPE, bias explained |
| CS 1: Gap analysis | ✅ 8-dimension capability comparison table |
| CS 1: Supply chain diagram | ✅ ASCII data flow diagram |
| CS 2: Fraud patterns | ✅ 5 UPI fraud patterns documented |
| CS 2: Detection pipeline | ✅ Rules→ML pipeline with ASCII diagram |
| CS 2: Regulatory awareness | ✅ RBI, NPCI, DPDP Act 2023 |
| CS 2: False positive cost | ✅ ₹7.2L/day customer revenue at risk |

---

*All work is original and uses synthetic data only. No real PII or production data was used.*
