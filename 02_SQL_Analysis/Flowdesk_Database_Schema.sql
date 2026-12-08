CREATE DATABASE IF NOT EXISTS flowdesk_saas;
USE flowdesk_saas;


CREATE TABLE accounts (
    account_id VARCHAR(20) PRIMARY KEY,
    company_name VARCHAR(100) NOT NULL,
    industry VARCHAR(50),
    company_size VARCHAR(50),
    signup_date DATE
);

CREATE TABLE subscriptions (
    subscription_id VARCHAR(20) PRIMARY KEY,
    account_id VARCHAR(20) NOT NULL,
    plan_tier VARCHAR(30),
    price_per_seat_usd DECIMAL(10,2),
    seats_purchased INT,
    status VARCHAR(30),
    days_to_renewal INT,
    mrr_usd DECIMAL(12,2),
    avg_monthly_active_users DECIMAL(10,2),
    seat_utilization_pct DECIMAL(6,4),
    CONSTRAINT fk_sub_account FOREIGN KEY (account_id) REFERENCES accounts(account_id)
);

CREATE TABLE usage_logs (
    usage_id VARCHAR(20) PRIMARY KEY,
    account_id VARCHAR(20) NOT NULL,
    month_start DATE,
    active_users INT,
    projects_created INT,
    CONSTRAINT fk_usage_account FOREIGN KEY (account_id) REFERENCES accounts(account_id)
);

CREATE TABLE support_tickets (
    ticket_id VARCHAR(20) PRIMARY KEY,
    account_id VARCHAR(20) NOT NULL,
    issue_type VARCHAR(50),
    resolution_hours DECIMAL(8,2),
    csat_score DECIMAL(3,1),
    sla_breach_flag TINYINT,
    CONSTRAINT fk_ticket_account FOREIGN KEY (account_id) REFERENCES accounts(account_id)
);