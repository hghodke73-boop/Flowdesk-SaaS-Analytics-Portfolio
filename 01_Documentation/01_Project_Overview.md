# Flowdesk SaaS – Business Performance & Customer Health Analysis

## 1. Project Overview

Flowdesk is a fictional SaaS company that provides subscription-based software services to businesses.

This project focuses on analyzing the company's business performance, subscription data, product usage, and customer support operations using SQL and Power BI.

The objective is to transform raw business data into meaningful insights that can help management understand revenue risk, customer behaviour, product adoption, and support performance.

## 2. Business Objectives

The main objectives of this project are:

- Analyze Monthly Recurring Revenue (MRR) and subscription performance.
- Identify active subscriptions that may be at risk.
- Understand customer product adoption and seat utilization.
- Evaluate customer satisfaction and support resolution time.
- Analyze SLA breach performance.
- Develop actionable business recommendations based on data.

## 3. Dataset Description

The project uses four datasets:

| Dataset | Description |
|---|---|
| Accounts | Customer details, company size, industry, and signup date |
| Subscriptions | Subscription plans, status, MRR, renewal dates, and seat utilization |
| Usage Logs | Monthly active users and projects created |
| Support Tickets | Support issue types, resolution time, CSAT scores, and SLA breaches |

### Dataset Size

| Dataset | Records |
|---|---:|
| Accounts | 250 |
| Subscriptions | 250 |
| Usage Logs | 1,500 |
| Support Tickets | 400 |

## 4. Tools and Technologies

- **MySQL:** Data storage, cleaning checks, querying, and business analysis.
- **Python:** Generating the project datasets.
- **Microsoft Excel:** Working with CSV data.
- **Power BI:** Interactive dashboards and business visualization.
- **DAX:** Creating calculated measures and KPIs.

## 5. Project Workflow

The project was completed through the following stages:

1. **Data Generation:** Generated the project datasets using Python.
2. **Database Preparation:** Imported the CSV datasets into MySQL.
3. **Data Quality Checks:** Checked missing values, duplicate records, and relationships between tables.
4. **SQL Analysis:** Used SQL queries to answer business questions.
5. **Power BI Development:** Created two interactive dashboard pages.
6. **Validation:** Compared Power BI calculations with SQL results.
7. **Business Insights:** Identified important findings and developed recommendations.

## 6. Power BI Dashboards

### Page 1 – Business Performance Overview

This dashboard focuses on the company's overall business and subscription performance.

Key Performance Indicators:
- Total MRR
- High Risk MRR
- High Risk Accounts
- Average Seat Utilization
- SLA Breach Rate

Key visualizations:
- MRR by Plan Tier and Subscription Status
- Monthly Active Users
- SLA Breach by Status
- Subscription Status Distribution

### Page 2 – Customer Health & Product Usage

This dashboard focuses on product adoption and customer support performance.

Key Performance Indicators:
- Average Seat Utilization
- Average CSAT Score
- Average Resolution Time
- SLA Breach Rate
- Total Support Tickets

Key visualizations:
- Monthly Product Usage Trend
- Monthly Projects Created
- Average Seat Utilization by Industry
- Average Resolution Time by Issue Type
- Average CSAT Score by Issue Type
- SLA Breach Rate by Issue Type

## 7. Key Business Findings

The analysis produced the following findings:

1. **Revenue Risk:** 13 active subscriptions met the high-risk criteria, representing $21,195 in MRR, approximately 5.01% of total recorded MRR.
2. **Subscription Status:** 35.2% of subscription records were Churned or Downgraded.
3. **Product Adoption:** Growth customers had the highest average monthly active users, while Scale customers had the highest average seat utilization.
4. **Customer Support:** Permissions / Seats issues had the lowest average CSAT score of 3.15 and the longest average resolution time of 24.30 hours.
5. **SLA Performance:** Billing issues had the highest SLA breach rate at 17.31%.
6. **Company Size:** Enterprise customers had the lowest average seat utilization at 54.64%, while Mid-Market customers had the highest at 60.12%.

## 8. Business Recommendations

Based on the analysis:

- Prioritize high-risk customers before their subscription renewal dates.
- Investigate reasons behind customer churn and downgrades.
- Improve product engagement across different subscription plans.
- Review recurring Permissions / Seats support issues.
- Improve the Billing support workflow to reduce SLA breaches.
- Provide targeted product training and onboarding to Enterprise customers.

## 9. Project Outcome

This project demonstrates how SQL, Python, and Power BI can be used together to analyze SaaS business data.

It showcases practical skills in data preparation, SQL querying, KPI development, dashboard creation, data validation, business analysis, and insight generation.

The final outcome is an interactive business intelligence solution that helps stakeholders understand business performance and identify areas for improvement.

## 10. Repository Structure

The project repository is organized into the following sections:

- `01_Documentation` – Project documentation.
- `02_SQL_Analysis` – Database schema and SQL analysis scripts.
- `03_Python_Data_Generation` – Python code used to generate datasets.
- `04_PowerBI_Dashboard` – Power BI dashboard file.
- `05_Dashboard_Screenshots` – Dashboard screenshots.

---

**Project:** Flowdesk SaaS – Business Performance & Customer Health Analysis  
**Project Type:** Data Analytics / Business Intelligence  
**Tools:** MySQL, Python, Power BI, DAX, Excel