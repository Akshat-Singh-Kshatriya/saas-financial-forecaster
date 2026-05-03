# SaaS Cash Runway & Scenario Modeling Engine

### Project Overview
A financial planning tool built to simulate company liquidity and unit economics. This project models the impact of growth and churn on cash reserves to support strategic decision-making for a hypothetical $2M seed-stage startup.

### Financial Metrics (Calculated from Real Data)
* **MRR (Monthly Recurring Revenue):** $316,986
* **ARR (Annual Recurring Revenue):** $3,803,829
* **ARPU (Avg Revenue Per User):** $61.27
* **Revenue Churn Rate:** 30.50%
* **LTV (Customer Lifetime Value):** $200.85

### Scenario Modeling
I developed three distinct financial paths based on a $350k/month burn rate:
1. **Base Case:** Historical churn (30.5%) leading to bankruptcy by Month 8.
2. **Optimistic:** 50% reduction in churn extending the runway indefinitely.
3. **Pessimistic:** Churn spike (1.5x) leading to zero-cash status by Month 6.

### Tech Stack
* **Language:** Python
* **Data Source:** [Telco Customer Churn Dataset: IBM](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)
* **Libraries:** Pandas (Data structuring), Matplotlib (standard visualizations).
