# SQL Analysis
## Flowdesk SaaS – Business Performance & Customer Health Analysis

## 1. Introduction

SQL was used to analyze the Flowdesk SaaS datasets and answer important business questions related to revenue, subscriptions, product adoption, and customer support.

MySQL was used to perform data quality checks, join related tables, calculate business metrics, and identify patterns that could help management make better decisions.

## 2. Database Tables

The analysis used four main tables:

| Table Name | Description |
|---|---|
| accounts_clean | Customer and company information |
| subscriptions_clean | Subscription plans, revenue, and seat utilization |
| usage_logs_clean | Monthly product usage information |
| support_tickets_clean | Customer support and satisfaction information |

The tables were connected using `account_id`.

## 3. Data Quality Validation

Before performing business analysis, SQL queries were used to validate the datasets.

### 3.1 Checking Record Counts

```sql
SELECT COUNT(*) FROM accounts_clean;

SELECT COUNT(*) FROM subscriptions_clean;

SELECT COUNT(*) FROM usage_logs_clean;

SELECT COUNT(*) FROM support_tickets_clean;
```

**Results:**

- Accounts: 250 records
- Subscriptions: 250 records
- Usage Logs: 1,500 records
- Support Tickets: 400 records

### 3.2 Checking Duplicate Records

Example:

```sql
SELECT account_id, COUNT(*)
FROM accounts_clean
GROUP BY account_id
HAVING COUNT(*) > 1;
```

Similar checks were performed for subscription_id, usage_id, and ticket_id.

**Result:** No duplicate unique identifiers were found.

### 3.3 Checking Account Relationships

Example:

```sql
SELECT s.account_id
FROM subscriptions_clean s
LEFT JOIN accounts_clean a
    ON s.account_id = a.account_id
WHERE a.account_id IS NULL;
```

Similar checks were performed for usage logs and support tickets.

**Result:** No unmatched account identifiers were found.

## 4. Business Questions and SQL Analysis

The following business questions were explored using SQL.

### Question 1: How much revenue is associated with high-risk active subscriptions?

**Objective:** Identify active subscriptions that may need attention before renewal.

**High-risk criteria:**
- Subscription status is Active.
- Renewal is due within 60 days.
- Seat utilization is below 40%.

```sql
SELECT
    SUM(mrr_usd) AS total_mrr,
    SUM(
        CASE
            WHEN status = 'Active'
             AND days_to_renewal <= 60
             AND seat_utilization_pct < 0.40
            THEN mrr_usd
            ELSE 0
        END
    ) AS high_risk_mrr,
    COUNT(
        CASE
            WHEN status = 'Active'
             AND days_to_renewal <= 60
             AND seat_utilization_pct < 0.40
            THEN account_id
        END
    ) AS high_risk_subscriptions
FROM subscriptions_clean;
```

**Results:**

| Metric | Value |
|---|---:|
| Total MRR | $423,210 |
| High-Risk MRR | $21,195 |
| High-Risk Subscriptions | 13 |
| High-Risk MRR Share | 5.01% |

**Insight:** Thirteen active subscriptions met the high-risk criteria. These accounts may need attention from the customer success team.

### Question 2: What is the distribution of subscriptions by status?

**Objective:** Understand how subscriptions are distributed across Active, Churned, and Downgraded categories.

```sql
SELECT
    status,
    COUNT(*) AS total_subscriptions,
    SUM(mrr_usd) AS total_mrr
FROM subscriptions_clean
GROUP BY status;
```

**Results:**

| Status | Subscriptions | Recorded MRR |
|---|---:|---:|
| Active | 162 | $267,915 |
| Churned | 45 | $80,075 |
| Downgraded | 43 | $75,220 |

**Insight:** Churned and Downgraded subscriptions together represent 35.2% of all subscription records.

### Question 3: How does product adoption differ across plan tiers?

**Objective:** Compare average monthly active users, seats purchased, and seat utilization among Active subscriptions.

```sql
SELECT
    plan_tier,
    COUNT(*) AS active_accounts,
    ROUND(AVG(avg_monthly_active_users), 2)
        AS avg_monthly_active_users,
    ROUND(AVG(seats_purchased), 2)
        AS avg_seats_purchased,
    ROUND(AVG(seat_utilization_pct) * 100, 2)
        AS avg_seat_utilization
FROM subscriptions_clean
WHERE status = 'Active'
GROUP BY plan_tier;
```

**Results:**

| Plan Tier | Active Accounts | Avg. Monthly Active Users | Avg. Seats Purchased | Avg. Seat Utilization |
|---|---:|---:|---:|---:|
| Growth | 50 | 41.10 | 72.10 | 56.05% |
| Starter | 54 | 34.32 | 59.59 | 57.47% |
| Scale | 58 | 32.37 | 55.83 | 59.93% |

**Insight:** Growth customers have the highest average monthly active users, while Scale customers have the highest average seat utilization.

### Question 4: Which support issue types have lower customer satisfaction and longer resolution times?

**Objective:** Evaluate customer support performance across issue categories.

```sql
SELECT
    issue_type,
    COUNT(ticket_id) AS total_tickets,
    ROUND(AVG(resolution_hours), 2)
        AS avg_resolution_hours,
    ROUND(
        AVG(
            CAST(NULLIF(TRIM(csat_score), '') AS DECIMAL(10,2))
        ), 2
    ) AS avg_csat_score
FROM support_tickets_clean
GROUP BY issue_type;
```

**Results:**

| Issue Type | Tickets | Avg. Resolution Time | Avg. CSAT |
|---|---:|---:|---:|
| Permissions / Seats | 101 | 24.30 hours | 3.15 |
| Onboarding | 103 | 22.23 hours | 3.20 |
| Billing | 104 | 24.14 hours | 3.23 |
| Bug / Technical | 92 | 22.14 hours | 3.24 |

**Insight:** Permissions / Seats issues have the lowest average CSAT and the longest average resolution time.

### Question 5: Which support issue types have the highest SLA breach rates?

**Objective:** Identify support categories where service-level performance may need improvement.

```sql
SELECT
    issue_type,
    COUNT(ticket_id) AS total_tickets,
    SUM(sla_breach_flag) AS total_breaches,
    ROUND(
        SUM(sla_breach_flag) * 100.0 /
        COUNT(ticket_id), 2
    ) AS sla_breach_rate
FROM support_tickets_clean
GROUP BY issue_type;
```

**Results:**

| Issue Type | Tickets | SLA Breaches | SLA Breach Rate |
|---|---:|---:|---:|
| Billing | 104 | 18 | 17.31% |
| Permissions / Seats | 101 | 14 | 13.86% |
| Onboarding | 103 | 13 | 12.62% |
| Bug / Technical | 92 | 11 | 11.96% |

**Insight:** Billing has the highest SLA breach rate at 17.31%.

### Question 6: How does company size affect seat utilization?

**Objective:** Compare seat utilization and average MRR across company sizes among Active subscriptions.

```sql
SELECT
    a.company_size,
    COUNT(s.account_id) AS active_accounts,
