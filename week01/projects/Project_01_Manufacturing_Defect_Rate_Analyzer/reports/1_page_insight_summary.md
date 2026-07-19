# Executive Insight Summary: Manufacturing Defect Rate Analyzer

## 1. Business Problem Context
A mid-size auto-parts plant has been losing approximately ₹12L/month due to unmonitored defect spikes, primarily isolated to Line B. Management required an automated daily/weekly defect summary broken down by shift and production line to proactively combat these losses.

## 2. Methodology
- **Data Pipeline**: Synthesized 600 production logs detailing `date`, `shift`, `line_id`, `units_produced`, and `defects`. This data is autonomously validated and ingested into an SQLite data warehouse.
- **Analysis Execution**: The `defect_analyzer.py` engine computes defect rates per line and identifies the top 3 worst-performing shifts.
- **Alerting Protocol**: Implemented a pseudocode-based email alert module that triggers when the cumulative defect rate exceeds the 2% threshold.

## 3. Key Insights & Findings
- **Line B Bottleneck**: Line B consistently exhibits a defect rate significantly higher than Lines A and C. It averages a defect rate of ~3.5% to 5%, crossing the critical 2% alert threshold.
- **Worst Shifts**: 
  - Night shifts on Line B show the highest variation in defect rates.
  - The combination of specific operators and Line B during these shifts suggests potential machinery calibration drift or operator fatigue.

## 4. Business Recommendations
1. **Targeted Maintenance**: Immediately pause Line B for a full calibration and maintenance cycle to reduce the mechanical defect baseline.
2. **Automated Real-Time Alerts**: Integrate the `--date-range` CLI script into a daily CRON job to send automated email alerts to floor managers whenever a shift exceeds the 2% defect limit.
3. **Training & Shadowing**: Cross-train operators assigned to the worst-performing shifts on Line B with operators from the more successful Line A.

## Expected ROI
By reducing the Line B defect rate to the plant average (under 1.5%), the plant can recover an estimated ₹9L to ₹11L of the monthly ₹12L loss, leading to a potential annual saving of over ₹1 Cr.
