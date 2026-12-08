# Power BI Dashboard and DAX Documentation
## Flowdesk SaaS – Business Performance & Customer Health Analysis

## 1. Introduction

Microsoft Power BI was used to develop interactive dashboards for analyzing Flowdesk SaaS business performance, customer health, product usage, and support operations.

The dashboards were developed using the cleaned datasets prepared in MySQL.

DAX measures were created to calculate important business KPIs and support data-driven analysis.

The Power BI report contains two dashboard pages:

1. Business Performance Overview
2. Customer Health & Product Usage

## 2. Data Model and Relationships

Four datasets were imported into Power BI:

- accounts_clean
- subscriptions_clean
- usage_logs_clean
- support_tickets_clean

The following relationships were established:

| Table 1 | Table 2 | Relationship | Filter Direction |
|---|---|---|---|
| accounts_clean | subscriptions_clean | One-to-one | Both |
| accounts_clean | usage_logs_clean | One-to-many | Single |
| accounts_clean | support_tickets_clean | One-to-many | Single |

The `account_id` column was used to connect the related tables.

The `month_start` column from usage_logs_clean was used for monthly product usage analysis.

## 3. Dashboard Page 1 – Business Performance Overview

### Objective

This dashboard provides an overview of business performance, subscription status, revenue risk, product activity, and SLA performance.

### 3.1 Key Performance Indicators (KPIs)

Five KPI cards were created:

| KPI | Purpose |
|---|---|
| Total MRR | Displays total recorded Monthly Recurring Revenue |
| High Risk MRR | Displays MRR associated with subscriptions meeting the high-risk criteria |
| High Risk Accounts | Counts active subscriptions meeting the high-risk criteria |
| Avg Seat Utilization % | Displays average seat utilization |
| SLA Breach Rate % | Displays the percentage of support tickets with SLA breaches |

### 3.2 Visualizations

**1. MRR by Plan Tier and Subscription Status**

- Visual: Stacked column chart
- Axis: Plan Tier
- Legend: Subscription Status
- Values: Sum of MRR

Purpose: Compare recorded MRR across subscription plans and statuses.

**2. Monthly Active Users**

- Visual: Line chart
- X-axis: Month
- Y-axis: Sum of Active Users

Purpose: Understand monthly product activity trends.

**3. SLA Breach by Status**

- Visual: Horizontal bar chart

Purpose: Visualize SLA breach performance across the status categories configured in the report.

**4. Subscription Status Distribution**

- Visual: Donut chart
- Legend: Subscription Status
- Values: Count of Subscription IDs

Categories:
- Active
- Churned
- Downgraded

Purpose: Understand the distribution of subscriptions by status.

### 3.3 Slicers and Interactivity

The dashboard includes:

- Industry slicer
- Company Size slicer
- Month slicer
- Reset Filters button

These controls allow users to interact with the dashboard and explore available data.

The Reset Filters button uses a bookmark to restore the saved filter state.

## 4. Dashboard Page 2 – Customer Health & Product Usage

### Objective

This dashboard focuses on product adoption, seat utilization, customer satisfaction, and support operations.

### 4.1 Key Performance Indicators (KPIs)

Five KPI cards were created:

| KPI | Purpose |
|---|---|
| Average Seat Utilization % | Measures the average usage of purchased seats |
| Average CSAT Score | Displays average customer satisfaction |
| Average Resolution Time | Shows average support ticket resolution time |
| SLA Breach Rate % | Displays the percentage of tickets breaching SLA |
| Total Support Tickets | Counts support tickets |

The average CSAT score is approximately 3.20, calculated from 360 valid numeric responses.

### 4.2 Visualizations

**1. Monthly Product Usage Trend**

- Visual: Line chart
- X-axis: Month
- Y-axis: Sum of Active Users
- Tooltip: Sum of Projects Created

Purpose: Understand changes in monthly product activity.

**2. Monthly Projects Created**

- Visual: Clustered column chart
- X-axis: Month
- Y-axis: Sum of Projects Created
- Tooltip: Sum of Active Users

Purpose: Track project creation activity over time.

**3. Average Seat Utilization by Industry**

- Visual: Horizontal bar chart
- Y-axis: Industry
- X-axis: Average Seat Utilization
- Tooltip: Total MRR

Purpose: Compare seat utilization across industries.

**4. Average Resolution Time by Issue Type**

- Visual: Horizontal bar chart
- Y-axis: Issue Type
- X-axis: Average Resolution Hours
- Tooltips: Ticket Count and Average CSAT Score

Purpose: Identify support categories with longer resolution times.

**5. Average CSAT Score by Issue Type**

- Visual: Clustered column chart
- X-axis: Issue Type
- Y-axis: Average CSAT Score
- Tooltips: Ticket Count and Average Resolution Time

Purpose: Compare customer satisfaction across support categories.

**6. SLA Breach Rate by Issue Type**

- Visual: Horizontal bar chart
- Y-axis: Issue Type
- X-axis: SLA Breach Rate
- Tooltips: Ticket Count and Average Resolution Time

Purpose: Identify issue categories with higher SLA breach rates.

### 4.3 Slicers and Interactivity

The dashboard includes:

- Industry slicer
- Company Size slicer
- Month slicer
- Reset Filters button

The slicers allow users to explore the available data. The Reset Filters button restores the saved filter state.

## 5. DAX Measures

The following DAX measures were developed for KPI calculations and dashboard analysis.

### 5.1 Total MRR

```dax
Total MRR =
SUM('flowdesk_saas subscriptions_clean'[mrr_usd])
```

Purpose: Calculates the sum of MRR across subscription records.

### 5.2 High Risk MRR

```dax
High Risk MRR =
CALCULATE(
    SUM('flowdesk_saas subscriptions_clean'[mrr_usd]),
    'flowdesk_saas subscriptions_clean'[status] = "Active",
    'flowdesk_saas subscriptions_clean'[days_to_renewal] <= 60,
    'flowdesk_saas subscriptions_clean'[seat_utilization_pct] < 0.40
)
```

Purpose: Calculates MRR associated with active subscriptions that meet the high-risk criteria.

### 5.3 High Risk Accounts

```dax
High Risk Accounts =
CALCULATE(
    DISTINCTCOUNT('flowdesk_saas subscriptions_clean'[account_id]),
    'flowdesk_saas subscriptions_clean'[status] = "Active",
    'flowdesk_saas subscriptions_clean'[days_to_renewal] <= 60,
    'flowdesk_saas subscriptions_clean'[seat_utilization_pct] < 0.40
)
```

Purpose: Counts distinct accounts meeting the high-risk criteria.

### 5.4 Average Seat Utilization %

```dax
Avg Seat Utilization % =
AVERAGE('flowdesk_saas subscriptions_clean'[seat_utilization_pct])
```

Purpose: Calculates average seat utilization.

### 5.5 SLA Breach Rate

```dax
SLA Breach Rate =
DIVIDE(
    SUM('flowdesk_saas support_tickets_clean'[sla_breach_flag]),
    COUNT('flowdesk_saas support_tickets_clean'[ticket_id]),
    0
)
```

Purpose: Calculates the proportion of support tickets that breached SLA.

### 5.6 Average CSAT Score

```dax
Average CSAT Score =
AVERAGE('flowdesk_saas support_tickets_clean'[csat_score])
```

Purpose: Calculates the average customer satisfaction score using valid numeric responses.

### 5.7 Average Resolution Time

```dax
Average Resolution Time =
AVERAGE('flowdesk_saas support_tickets_clean'[resolution_hours])
```

Purpose: Calculates the average time required to resolve support tickets.

### 5.8 Total Support Tickets

```dax
Total Support Tickets =
COUNT('flowdesk_saas support_tickets_clean'[ticket_id])
```

Purpose: Calculates the total number of support tickets.

## 6. Dashboard Validation

The DAX calculations and dashboard results were compared with SQL query outputs.

The following metrics were validated:

- Total MRR
- High Risk MRR
- High Risk Accounts
- Average Seat Utilization
- SLA Breach Rate
- Average CSAT Score
- Average Resolution Time
- Total Support Tickets
- Monthly Active Users
- Monthly Projects Created
- Average Seat Utilization by Industry
- Average Resolution Time by Issue Type
- Average CSAT by Issue Type
- SLA Breach Rate by Issue Type

The results were checked against SQL analysis to improve the reliability of dashboard calculations.

### CSAT Validation

The support ticket dataset contained 400 records, including 40 empty-string CSAT responses and 360 numeric responses.

The average CSAT score was calculated using the valid numeric responses:

1,153 / 360 = 3.2028 ≈ 3.20

The CSAT column was converted to Decimal Number in Power Query so that blank responses were excluded from the average calculation.

## 7. Important Data Model Consideration

The monthly slicer uses `month_start` from the usage_logs_clean table.

Because the Usage Logs relationship uses single-direction filtering from Accounts to Usage Logs, the monthly slicer does not filter backwards through Accounts to Subscriptions.

Therefore,