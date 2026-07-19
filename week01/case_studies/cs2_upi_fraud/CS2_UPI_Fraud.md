# Case Study 2 — UPI Fraud Patterns in Indian Banking

**Domain:** Banking / Finance | **Author:** Saksham Gupta | **Date:** July 2025

> **Sources:** RBI Annual Report 2024, NPCI Digital Payments Statistics, FIS Global Payments Report 2023.

---

## Executive Summary

UPI processed **13.89 billion transactions worth ₹20.64 lakh crore** in Q1 2025 (NPCI). With scale came fraud: NPCI reports a 43% YoY increase in UPI-related fraud complaints in 2024. This case study analyses the most common fraud patterns, proposes a **layered detection ladder (rules → ML)**, and designs a detection pipeline that balances fraud prevention with customer experience.

---

## Section 1: Common UPI Fraud Patterns

### 1.1 Phishing / Social Engineering
**Pattern:** Fraudster sends SMS/WhatsApp posing as bank, asks victim to share UPI PIN or OTP.
- **Data Signal:** Transaction to a new beneficiary within 5 minutes of a support call event.
- **Frequency:** ~38% of fraud cases (RBI 2024).

### 1.2 Mule Accounts (Money Laundering)
**Pattern:** Legitimate accounts used to receive and quickly forward stolen funds.
- **Data Signal:** Account receives large inbound, then makes multiple rapid outbound transfers to different beneficiaries.
- **Frequency:** ~24% of fraud cases.

### 1.3 Velocity Attacks
**Pattern:** Fraudster attempts many small transactions rapidly, probing for valid UPI IDs.
- **Data Signal:** > 5 transactions in 10 minutes to new or varied beneficiaries.
- **Frequency:** ~19% of fraud cases.

### 1.4 QR Code Tampering
**Pattern:** Physical QR codes at shops replaced with fraudster's QR.
- **Data Signal:** Merchant account receiving payments from geographically inconsistent locations.
- **Frequency:** ~11% of fraud cases.

### 1.5 Fake Collect Requests
**Pattern:** Victim approves a "collect" request (payment request) thinking it's a refund.
- **Data Signal:** Collect requests from new or unverified VPAs, approved within 60 seconds.
- **Frequency:** ~8% of fraud cases.

---

## Section 2: Rule Examples for Detection Ladder

### Layer 1 — Hard Rules (Immediate Block)
| Rule | Logic | Action |
|---|---|---|
| R1: Velocity | > 5 txns in 10 min to new beneficiary | Block + OTP |
| R2: Large new-ben | Amount > ₹50,000 to beneficiary < 24h old | Block + call |
| R3: PIN attempt | > 3 failed PIN attempts in 5 min | Lock account |
| R4: Night large | Amount > ₹1,00,000 between 11 PM – 6 AM | Extra auth |

### Layer 2 — Soft Rules (Flag for Review)
| Rule | Logic | Action |
|---|---|---|
| S1: Device change | New device + transaction > ₹5,000 | OTP verification |
| S2: Geo-anomaly | IP location changes by > 500 km in 1 hour | SMS alert |
| S3: Round amount | Exact round amounts to new beneficiary | Log + monitor |

### Layer 3 — ML Scoring (Future State)
- **Features:** velocity, beneficiary age, device fingerprint, amount percentile, time-of-day, geo-distance.
- **Model:** XGBoost or LightGBM binary classifier.
- **Output:** Fraud probability score 0–1; threshold > 0.7 triggers review.
- **Training data:** 12 months of labelled transactions (confirmed fraud + confirmed legitimate).

---

## Section 3: Detection Pipeline

```
┌─────────────────────────────────────────────────────────────────────┐
│              UPI FRAUD DETECTION PIPELINE                            │
└─────────────────────────────────────────────────────────────────────┘

   [TRANSACTION INITIATED]
           │
           ▼
   ┌───────────────┐     PASS        ┌──────────────────┐
   │ Layer 1       │───────────────▶ │ Layer 2          │
   │ Hard Rules    │                 │ Soft Rules       │
   │ Engine        │   FAIL ───────▶ │ + Risk Score     │
   └───────────────┘    │            └──────────────────┘
           │            │                     │
           │            │                     │ SUSPICIOUS
           │            ▼                     ▼
           │    ┌───────────────┐   ┌──────────────────┐
           │    │ BLOCK         │   │ Layer 3           │
           │    │ Transaction   │   │ ML Scorer         │
           │    │ + Alert User  │   │ (Future Phase)    │
           │    └───────────────┘   └──────────────────┘
           │                                 │
           │                                 │ Score > 0.7
           │                                 ▼
           │                        ┌──────────────────┐
           │                        │ Analyst Queue    │
           │                        │ (Human Review)   │
           │                        └──────────────────┘
           │
           ▼ (all passing txns)
   ┌───────────────┐
   │ APPROVED      │──▶  Transaction Completed
   │ + Logged      │──▶  Behaviour Profile Updated
   └───────────────┘

   Pipeline latency target: < 200ms (hard rules), < 500ms (ML score)
   Storage: All transaction events → Apache Kafka → data lake for model retraining
```

---

## Section 4: Regulatory Awareness

| Regulation | Relevance |
|---|---|
| **RBI Circular on Fraud Management** | Banks must report fraud > ₹1L within 7 days |
| **NPCI Dispute Resolution** | 45-day window for customer complaints |
| **DPDP Act 2023** | Customer transaction data requires consent before use for analytics |
| **PCI-DSS** | Payment card + UPI infrastructure must meet security standards |
| **RBI Master Direction on KYC** | Beneficiary verification obligations |

---

## Section 5: False Positive Cost Analysis (Bonus)

> **Problem:** Aggressive fraud rules block legitimate transactions → frustrated customers.

| Metric | Value |
|---|---|
| Estimated false positive rate (hard rules only) | 1.5% |
| Daily UPI transactions at mid-sized bank | 500,000 |
| Estimated false positives/day | 7,500 transactions |
| Customer churn risk per blocked txn | 0.8% abandon the app |
| Estimated daily churn due to false positives | ~60 customers |
| Customer LTV | ₹12,000 |
| **Daily revenue at risk from false positives** | **₹7,20,000** |

**Recommendation:** Tune hard rules conservatively (precision > recall at Layer 1).
Reserve high-recall aggressive detection for Layer 3 ML scoring where context is richer.

---

## References
1. RBI Annual Report 2024 — Digital Payments and Fraud Statistics
2. NPCI Monthly Dashboard (npci.org.in)
3. FIS Global Payments Report 2023
4. DPDP Act 2023 — Digital Personal Data Protection
5. RBI Master Direction on Fraud Risk Management in Payment Systems (2024)
