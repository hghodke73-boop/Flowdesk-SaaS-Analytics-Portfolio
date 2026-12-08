# Data Cleaning and Preparation
## Flowdesk SaaS – Business Performance & Customer Health Analysis

## 1. Introduction

Data cleaning and preparation are important steps in any data analytics project.

Before performing business analysis, the Flowdesk SaaS datasets were checked for missing values, duplicate records, incorrect data, and inconsistencies.

The objective was to ensure that the datasets were reliable enough for SQL analysis and Power BI dashboard development.

## 2. Datasets Used

Four datasets were used in this project:

| Dataset | Table Name | Records |
|---|---|---:|
| Accounts | accounts_clean | 250 |
| Subscriptions | subscriptions_clean | 250 |
| Usage Logs | usage_logs_clean | 1,500 |
| Support Tickets | support_tickets_clean | 400 |

## 3. Data Quality Checks

The following checks were performed using SQL.

### 3.1 Record Count Validation

The total number of records in each table was checked.

| Table | Expected Records | Actual Records |
|---|---:|---:|
| accounts_clean | 250 | 250 |
| subscriptions_clean | 250 | 250 |
| usage_logs_clean | 1,500 | 1,500 |
| support_tickets_clean | 400 | 400 |

All four tables contained the expected number of records.

### 3.2 Duplicate Record Checks

Unique identifier columns were checked for duplicate values.

| Table | Unique Identifier | Result |
|---|---|---|
| accounts_clean | account_id | No duplicates |
| subscriptions_clean | subscription_id | No duplicates |
| usage_logs_clean | usage_id | No duplicates |
| support_tickets_clean | ticket_id | No duplicates |

All primary identifiers were unique.

### 3.3 Missing Value Checks

Important columns were checked for NULL or empty values.

**Accounts table**

The following columns were checked:
- account_id
- company_name
- company_size
- industry
- signup_date

No missing or empty values were found in these columns.

**Subscriptions table**

The following columns were checked:
- account_id
- plan_tier
- status
- mrr_usd
- seat_utilization_pct
- days_to_renewal

No missing or empty values were found in these columns.

**Usage Logs table**

The following columns were checked:
- account_id
- month_start
- active_users
- projects_created

No missing or empty values were found in these columns.

**Support Tickets table**

The following columns were checked:
- issue_type
- resolution_hours
- sla_breach_flag
- csat_score

No NULL values were found in these checks. However, 40 empty-string values were identified in csat_score.

## 4. CSAT Data Quality Issue

During the analysis, an issue was identified in the `csat_score` column of the support tickets dataset.

Out of 400 support tickets:
- 360 records contained numeric CSAT scores.
- 40 records contained empty strings.

The empty strings needed to be excluded from average CSAT calculations.

The total of the valid numeric CSAT scores was 1,153.

Therefore:

Average CSAT = 1,153 / 360 = 3.2028

The final average CSAT score was approximately **3.20**.

In Power BI, the `csat_score` column was converted to Decimal Number using Power Query so that the average calculation used numeric responses.

**Important:** Empty CSAT responses were not treated as actual zero ratings.

## 5. SLA Breach Data Validation

The `sla_breach_flag` column was checked to understand the distribution of SLA breaches.

| SLA Breach Flag | Number of Tickets |
|---|---:|
| 0 – No Breach | 344 |
| 1 – Breach | 56 |
| **Total** | **400** |

The overall SLA breach rate was:

56 / 400 × 100 = **14%**

All 400 records had valid SLA breach flags.

## 6. Relationship and Foreign Key Checks

The account identifiers were checked across the related tables to ensure that every subscription, usage log, and support ticket was linked to a valid account.

The following checks were performed:

- subscriptions_clean.account_id against accounts_clean.account_id
- usage_logs_clean.account_id against accounts_clean.account_id
- support_tickets_clean.account_id against accounts_clean.account_id

No unmatched account identifiers were found.

This confirmed that the account relationships were consistent across the datasets.

## 7. Power BI Data Preparation

The datasets were imported into Power BI for dashboard development.

The following relationships were established:

| Table 1 | Table 2 | Relationship |
|---|---|---|
| accounts_clean | subscriptions_clean | One-to-one |
| accounts_clean | usage_logs_clean | One-to-many |
| accounts_clean | support_tickets_clean | One-to-many |

The model used single-direction filtering from Accounts to Usage Logs and Support Tickets, and bidirectional filtering between Accounts and Subscriptions.

The `month_start` column from Usage Logs was used for monthly analysis and dashboard filtering.

The CSAT column was converted to Decimal Number in Power Query to support numerical calculations.

## 8. Data Preparation Outcome

The data quality checks confirmed the following:

- All four datasets contained the expected number of records.
- No duplicate unique identifiers were found.
- No missing values were found in the checked business-critical columns.
- Forty empty-string CSAT responses were identified and excluded from average CSAT calculations.
- All account relationships passed the foreign key checks.
- The SLA breach data was validated.
- The datasets were prepared for SQL analysis and Power BI visualization.

## 9. Conclusion

The data cleaning and preparation stage helped establish a reliable foundation for the Flowdesk SaaS analytics project.

By checking record counts, duplicate identifiers, missing values, CSAT responses, and table relationships, the datasets were prepared for further business analysis.

This stage helped improve the reliability of the calculations and insights presented in the final dashboards.

---

**Tools Used:** MySQL, Power BI Power Query  
**Project:** Flowdesk SaaS – Business Performance & Customer Health Analysis