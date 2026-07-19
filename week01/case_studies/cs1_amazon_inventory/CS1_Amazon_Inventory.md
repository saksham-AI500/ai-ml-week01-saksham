# Case Study 1 — How Amazon Uses Data for Inventory Optimization

**Domain:** Retail / Technology | **Author:** Saksham Gupta | **Date:** July 2025

> **Sources:** AWS re:Invent talks, Amazon Science blog, AWS case studies (cited inline).

---

## Executive Summary

Amazon processes **1.6 million shipments per day** globally. The core engine behind this efficiency is not logistics — it is **demand forecasting powered by machine learning** applied across a data lake spanning orders, browsing history, seasonality, and supplier lead times. This case study analyses Amazon's public approach and derives actionable lessons for a **3-store regional grocery chain** attempting to reduce stock-outs and overstock by 20%.

---

## Section 1: Data Sources Amazon Likely Uses

*(Based on public AWS documentation and Amazon Science publications)*

| Data Source | Description | Frequency |
|---|---|---|
| **Order history** | SKU-level purchase data per region | Real-time |
| **Browse/clickstream** | Products viewed but not bought (intent signal) | Real-time |
| **Seasonality index** | Holiday patterns, local festivals, weather | Weekly |
| **Supplier lead times** | Dynamic: actual vs promised delivery windows | Per shipment |
| **Returns data** | Reverse logistics signals product quality issues | Daily |
| **Competitor pricing** | Price elasticity signals | Hourly (scraped) |
| **Social trends** | Viral products on social media | Real-time |

**Key insight:** Amazon treats *unsold* browse data as inventory signal — items with rising browse-but-no-buy rates get pre-stocked before demand materialises.

*Source: [Amazon Science: Forecasting at Amazon](https://www.amazon.science/blog/how-amazon-forecasts-demand)*

---

## Section 2: Forecast Error Metrics Amazon Optimizes For

### MAPE — Mean Absolute Percentage Error
```
MAPE = (1/n) × Σ |Actual - Forecast| / Actual × 100
```
- Amazon targets MAPE < 5% for high-velocity SKUs.
- MAPE breaks down for low-volume or intermittent demand (division-by-zero problem).

### Bias
```
Bias = (1/n) × Σ (Forecast - Actual)
```
- Positive bias = systematically over-forecasting (causes overstock)
- Negative bias = systematically under-forecasting (causes stock-out)
- Amazon monitors bias separately from MAPE to catch directional errors.

### WAPE — Weighted MAPE (Amazon's Preferred)
```
WAPE = Σ |Actual - Forecast| / Σ Actual × 100
```
- WAPE gives more weight to high-revenue SKUs automatically.
- Recommended metric for regional retailers too.

### Safety Stock Formula (Classic EOQ-based)
```
Safety Stock = Z × σ_demand × √Lead_time
Where:
  Z = service level factor (1.65 for 95%, 2.05 for 98%)
  σ_demand = standard deviation of daily demand
  Lead_time = supplier replenishment time in days
```
See `safety_stock_demo.py` for a working Python implementation.

---

## Section 3: Gap Analysis — Amazon vs 3-Store Grocery Chain

### Capability Comparison Table

| Capability | Amazon | 3-Store Grocery Chain | Gap |
|---|---|---|---|
| **Demand forecasting** | ML models (DeepAR) on years of data | Excel/intuition | 🔴 Critical |
| **Data infrastructure** | Petabyte-scale data lake (S3 + Redshift) | Disconnected POS systems | 🔴 Critical |
| **Replenishment automation** | Fully automated reorder triggers | Manual reorder calls | 🔴 Critical |
| **Lead time tracking** | Real-time supplier API integration | Phone calls / email | 🟡 Moderate |
| **Inventory visibility** | Real-time across all warehouses | Once-daily stock count | 🟡 Moderate |
| **Seasonality modelling** | Festival, weather, local event data | None | 🔴 Critical |
| **Returns processing** | Automated reverse logistics | Manual restocking | 🟡 Moderate |
| **Pricing elasticity** | Real-time price optimization | Fixed price list | 🟢 Low priority |

### Actionable Takeaways for Regional Retailers

| Priority | Action | Cost | Timeline |
|---|---|---|---|
| 1 | Connect POS system to a central database (PostgreSQL) | ₹40,000 | Month 1 |
| 2 | Implement safety stock formula (Python script, weekly run) | ₹0 | Month 1 |
| 3 | Calculate WAPE per SKU — focus on top 20% revenue SKUs | ₹0 | Month 2 |
| 4 | Track supplier actual vs promised lead times | ₹0 | Month 2 |
| 5 | Seasonal demand index using 12 months of POS history | ₹0 | Month 3 |
| 6 | Simple reorder alert when stock < safety stock level | ₹15,000 | Month 3 |

---

## Bonus: Supply Chain Data Flow Diagram

```
┌──────────────────────────────────────────────────────────────────┐
│           AMAZON-STYLE SUPPLY CHAIN DATA FLOW                     │
└──────────────────────────────────────────────────────────────────┘

   [DEMAND SIGNALS]          [FORECASTING]         [REPLENISHMENT]
   ┌────────────────┐     ┌──────────────┐       ┌───────────────┐
   │ Customer Orders│────▶│              │       │  Auto Reorder │
   │ Browse Data    │────▶│  ML Forecast │──────▶│  Trigger      │
   │ Seasonality    │────▶│  Engine      │       │               │
   │ Returns        │────▶│  (DeepAR /  │       │  • PO to      │
   │ Social Trends  │────▶│   Prophet)  │       │    Supplier   │
   └────────────────┘     └──────────────┘       │  • Route to   │
                                │                │    Warehouse  │
                                ▼                └───────────────┘
                         ┌──────────────┐
                         │  Inventory   │       ┌───────────────┐
                         │  Optimizer   │──────▶│  Last Mile    │
                         │  (Safety     │       │  Delivery     │
                         │   Stock +    │       │  Scheduling   │
                         │   WAPE KPIs) │       └───────────────┘
                         └──────────────┘

   [REGIONAL GROCERY — SIMPLIFIED VERSION]

   POS System ──▶ PostgreSQL ──▶ Python Script ──▶ Reorder Alert
   (daily export)  (central DB)  (safety stock)    (WhatsApp/email)
```

---

## References
1. Amazon Science Blog — Demand Forecasting: https://www.amazon.science/
2. AWS re:Invent 2022 — Supply Chain Analytics
3. Hyndman & Athanasopoulos — Forecasting: Principles and Practice (free online)
4. NPCI Annual Report 2024 — Digital Payments Statistics
