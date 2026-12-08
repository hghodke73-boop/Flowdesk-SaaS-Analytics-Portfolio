
USE flowdesk_saas;

-- =====================================================
-- 1. MONTHLY USAGE TREND AND MONTH-OVER-MONTH CHANGE
-- =====================================================

WITH monthly_account_usage AS (
    SELECT
        account_id,
        month_start,
        SUM(active_users) AS total_active_users,
        SUM(projects_created) AS total_projects
    FROM usage_logs
    GROUP BY account_id, month_start
),

usage_with_lag AS (
    SELECT
        account_id,
        month_start,
        total_active_users,
        total_projects,
        LAG(total_active_users) OVER (
            PARTITION BY account_id
            ORDER BY month_start
        ) AS prev_month_users
    FROM monthly_account_usage
)

SELECT
    account_id,
    month_start,
    total_active_users,
    total_projects,
    prev_month_users,
    ROUND(
        100.0 * (total_active_users - prev_month_users)
        / NULLIF(prev_month_users, 0),
        1
    ) AS mom_change_pct
FROM usage_with_lag
WHERE month_start = (
    SELECT MAX(month_start)
    FROM usage_logs
)
ORDER BY mom_change_pct ASC;


-- =====================================================
-- 2. MRR BREAKDOWN AND LOW-UTILIZATION RISK BY PLAN
-- =====================================================

SELECT
    s.plan_tier,
    s.status,
    COUNT(DISTINCT s.account_id) AS account_count,
    SUM(s.mrr_usd) AS total_mrr_usd,
    ROUND(AVG(s.seat_utilization_pct) * 100, 1)
        AS avg_utilization_pct,
    SUM(
        CASE
            WHEN s.status IN ('Active', 'Downgraded')
                 AND s.seat_utilization_pct < 0.40
                 AND s.days_to_renewal <= 60
            THEN s.mrr_usd
            ELSE 0
        END
    ) AS urgent_60d_at_risk_mrr
FROM subscriptions s
GROUP BY
    s.plan_tier,
    s.status
ORDER BY total_mrr_usd DESC;


-- =====================================================
-- 3. SUPPORT PERFORMANCE BY SUBSCRIPTION STATUS
-- =====================================================

SELECT
    s.status,
    COUNT(DISTINCT a.account_id) AS accounts_count,
    COUNT(t.ticket_id) AS tickets_count,
    COALESCE(SUM(t.sla_breach_flag), 0)
        AS sla_breach_count,
    ROUND(AVG(t.resolution_hours), 1)
        AS avg_hrs_to_resolve,
    ROUND(
        AVG(
            CAST(
                NULLIF(TRIM(t.csat_score), '')
                AS DECIMAL(10,2)
            )
        ),
        2
    ) AS avg_csat_score
FROM accounts a
JOIN subscriptions s
    ON a.account_id = s.account_id
LEFT JOIN support_tickets t
    ON a.account_id = t.account_id
GROUP BY s.status
ORDER BY accounts_count DESC;


-- =====================================================
-- 4. PRIORITY RESCUE LIST
-- =====================================================

WITH account_risk AS (
    SELECT
        a.account_id,
        a.company_name,
        a.industry,
        a.company_size,
        s.plan_tier,
        s.status,
        s.days_to_renewal,
        s.mrr_usd,

        ROUND(
            s.seat_utilization_pct * 100,
            1
        ) AS seat_util_pct,

        COALESCE(t.sla_breaches, 0) AS sla_breaches,

        RANK() OVER (
            ORDER BY
                s.mrr_usd DESC,
                s.days_to_renewal ASC
        ) AS priority_rank

    FROM subscriptions s

    JOIN accounts a
        ON s.account_id = a.account_id

    LEFT JOIN (
        SELECT
            account_id,
            SUM(sla_breach_flag) AS sla_breaches
        FROM support_tickets
        GROUP BY account_id
    ) t
        ON a.account_id = t.account_id

    WHERE s.status = 'Active'
      AND s.days_to_renewal <= 60
      AND s.seat_utilization_pct < 0.40
)

SELECT *
FROM account_risk
ORDER BY priority_rank
LIMIT 20;
