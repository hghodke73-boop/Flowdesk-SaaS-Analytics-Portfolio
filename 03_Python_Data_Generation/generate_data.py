from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

base_dir = Path(r"C:\Users\Mai-Computer\Desktop\Flowdesk-SaaS-Analytics-Portfolio\03_Python_Data_Generation")
raw_dir = base_dir / "data" / "raw"
raw_dir.mkdir(parents=True, exist_ok=True)

# 1. Accounts (250 B2B companies)
industries = ["FinTech", "Healthcare", "Logistics", "Retail", "EdTech", "Manufacturing"]
sizes = ["SMB (10-50)", "Mid-Market (51-250)", "Enterprise (251+)"]
signup_dates = pd.date_range("2025-01-01", "2026-06-30", periods=250)

accounts = pd.DataFrame({
    "account_id": [f"ACC-{1000 + i}" for i in range(250)],
    "company_name": [f"Company_{i+1}" for i in range(250)],
    "industry": rng.choice(industries, size=250, p=[0.2, 0.15, 0.2, 0.15, 0.15, 0.15]),
    "company_size": rng.choice(sizes, size=250, p=[0.45, 0.35, 0.20]),
    "signup_date": pd.to_datetime(rng.choice(signup_dates, size=250)).strftime("%Y-%m-%d"),
})

# Inject messy issues into accounts: 3 duplicate rows + missing industry
dup_rows = accounts.iloc[[5, 42, 108]].copy()
accounts = pd.concat([accounts, dup_rows], ignore_index=True)
accounts.loc[12, "industry"] = None
accounts.loc[77, "signup_date"] = "2026/04/15"  # mixed date format

# 2. Subscriptions (1 subscription row per account)
plans = [("Starter", 15), ("Growth", 25), ("Scale", 40)]
plan_idx = rng.integers(0, len(plans), size=250)
plan_names = [plans[i][0] for i in plan_idx]
price_per_seat = [plans[i][1] for i in plan_idx]
seats_purchased = rng.integers(10, 120, size=250)
statuses = rng.choice(["Active", "Downgraded", "Churned"], size=250, p=[0.65, 0.20, 0.15])

# Make downgraded/churned accounts more likely to have lower usage later
subscriptions = pd.DataFrame({
    "subscription_id": [f"SUB-{5000 + i}" for i in range(250)],
    "account_id": accounts["account_id"].iloc[:250].values,
    "plan_tier": plan_names,
    "price_per_seat_usd": price_per_seat,
    "seats_purchased": seats_purchased,
    "status": statuses,
    "days_to_renewal": rng.integers(10, 180, size=250),
})
subscriptions["mrr_usd"] = subscriptions["seats_purchased"] * subscriptions["price_per_seat_usd"]
subscriptions.loc[25, "seats_purchased"] = -10  # impossible negative seats

# 3. Usage Logs (6 monthly snapshots per account = 1,500 rows)
months = ["2026-07-01", "2026-08-01", "2026-09-01", "2026-10-01", "2026-11-01", "2026-12-01"]
usage_rows = []
for idx, row in subscriptions.iterrows():
    base_ratio = rng.uniform(0.15, 0.95)
    if row["status"] in ["Downgraded", "Churned"]:
        base_ratio = rng.uniform(0.05, 0.45)
    for m_i, m in enumerate(months):
        drift = -0.05 * m_i if row["status"] == "Downgraded" else rng.uniform(-0.04, 0.04)
        ratio = np.clip(base_ratio + drift, 0.0, 1.05)
        active_users = int(round(max(row["seats_purchased"], 10) * ratio))
        if idx == 40 and m_i == 2:
            active_users = -5  # negative active users anomaly
        usage_rows.append({
            "usage_id": f"USG-{len(usage_rows)+1:05d}",
            "account_id": row["account_id"],
            "month_start": m,
            "active_users": active_users,
            "projects_created": int(rng.poisson(lam=max(active_users * 0.4, 1))),
        })

usage_logs = pd.DataFrame(usage_rows)
usage_logs.loc[19, "active_users"] = np.nan  # missing value

# 4. Support Tickets (400 ticket records)
ticket_types = ["Billing", "Bug / Technical", "Onboarding", "Permissions / Seats"]
support_tickets = pd.DataFrame({
    "ticket_id": [f"TKT-{9000 + i}" for i in range(400)],
    "account_id": rng.choice(accounts["account_id"].iloc[:250].values, size=400),
    "issue_type": rng.choice(ticket_types, size=400),
    "resolution_hours": np.round(rng.exponential(scale=24, size=400), 1),
    "csat_score": rng.choice([1, 2, 3, 4, 5, np.nan], size=400, p=[0.12, 0.15, 0.23, 0.25, 0.15, 0.10]),
})

accounts.to_csv(raw_dir / "accounts_raw.csv", index=False)
subscriptions.to_csv(raw_dir / "subscriptions_raw.csv", index=False)
usage_logs.to_csv(raw_dir / "usage_logs_raw.csv", index=False)
support_tickets.to_csv(raw_dir / "support_tickets_raw.csv", index=False)

print("Generated 4 raw CSV files in:", raw_dir)