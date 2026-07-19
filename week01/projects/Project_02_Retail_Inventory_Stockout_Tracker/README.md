# Retail Inventory Stock-Out Tracker

## Business Problem
Grocery chain facing customer complaints about stock-outs on fast-moving SKUs. Ops team needs a daily critical stock list.

## Features
- **Data Engineering**: Cleans nulls, type-casts, and outputs `critical_stock.csv` sorted by revenue impact.
- **Data Science**: Calculates `days_until_stockout` and provides a category-wise stock histogram.
- **API Design**: Defined REST schema for critical inventory retrieval.
- **Bonus**: 7-day stock projection simulation.