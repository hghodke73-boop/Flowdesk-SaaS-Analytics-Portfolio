# Business Insights and Recommendations
## Flowdesk SaaS – Business Performance & Customer Health Analysis

## 1. Introduction

The purpose of this analysis was to convert the results of SQL queries and Power BI dashboards into meaningful business insights.

Six key areas were analyzed:

1. Revenue risk
2. Subscription status
3. Product adoption by plan tier
4. Customer support satisfaction and resolution time
5. SLA performance
6. Company size and seat utilization

The following sections explain the findings and provide recommendations based on the available data.

## 2. Insight 1 – Revenue Risk Analysis

**Business Question:** How much revenue is associated with active subscriptions that may be at risk?

### Findings

- Total MRR: $423,210
- High-Risk MRR: $21,195
- High-Risk Subscriptions: 13
- High-Risk MRR Share: 5.01%

A subscription was classified as high risk when:
- Subscription status was Active.
- Renewal was due within 60 days.
- Seat utilization was below 40%.

### Interpretation

Thirteen active subscriptions met the high-risk criteria.

These customers have low product usage and upcoming renewal dates, which may indicate a risk of non-renewal.

Scale accounts contribute the largest share of high-risk MRR, while Starter accounts have closer average renewal dates.

### Recommendations

- Prioritize high-value Scale accounts for customer success follow-ups.
- Contact Starter customers early because their average renewal dates are closer.
- Investigate low product adoption among Growth accounts.
- Provide product training and engagement support where needed.

**Business Value:** Helps the customer success team prioritize accounts that may need attention before renewal.

*Note: High-risk MRR is a risk indicator, not confirmed lost revenue.*

## 3. Insight 2 – Subscription Status Analysis

**Business Question:** What is the distribution of subscriptions across Active, Churned, and Downgraded statuses?

### Findings

| Subscription Status | Accounts | Recorded MRR |
|---|---:|---:|
| Active | 162 | $267,915 |
| Churned | 45 | $80,075 |
| Downgraded | 43 | $75,220 |
| **Total** | **250** | **$423,210** |

Additional findings:
- 88 subscriptions were Churned or Downgraded.
- They represent 35.2% of all subscriptions.
- Their recorded MRR was $155,295.

### Interpretation

More than one-third of the subscription records were either Churned or Downgraded.

This indicates that customer retention deserves attention.

### Recommendations

- Investigate why customers are cancelling or downgrading.
- Review common issues related to pricing, product usage, and customer support.
- Identify opportunities to improve customer retention.
- Monitor subscription status regularly.

**Business Value:** Helps management understand subscription distribution and identify areas where retention efforts may be needed.

*Note: The dataset does not contain historical