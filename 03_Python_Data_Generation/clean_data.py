from pathlib import Path
import pandas as pd

base_dir = Path(r"C:\Users\Mai-Computer\Desktop\Flowdesk-SaaS-Analytics-Portfolio\03_Python_Data_Generation")
raw_dir = base_dir / "data" / "raw"
clean_dir = base_dir / "data" / "cleaned"
clean_dir.mkdir(parents=True, exist_ok=True)

accounts = pd.read_csv(raw_dir / "accounts_raw.csv")
subscriptions = pd.read_csv(raw_dir / "subscriptions_raw.csv")
usage_logs = pd.read_csv(raw_dir / "usage_logs_raw.csv")
support_tickets = pd.read_csv(raw_dir / "support_tickets_raw.csv")

# Clean accounts: remove duplicate account_ids, fill missing industry, standardize dates
accounts = accounts.drop_duplicates(subset=["account_id"], keep="first").copy()
accounts["industry"] = accounts["industry"].fillna("Unknown")
accounts["signup_date"] = pd.to_datetime(accounts["signup_date"], format="mixed").dt.strftime("%Y-%m-%d")

# Clean subscriptions: fix negative seats and recalculate MRR
subscriptions.loc[subscriptions["seats_purchased"] <= 0, "seats_purchased"] = 10
subscriptions["mrr_usd"] = subscriptions["seats_purchased"] * subscriptions["price_per_seat_usd"]

# Clean usage_logs: fix negative active_users, fill missing active_users with median by account
usage_logs.loc[usage_logs["active_users"] < 0, "active_users"] = 0
usage_logs["active_users"] = usage_logs.groupby("account_id")["active_users"].transform(
    lambda s: s.fillna(s.median())
).round().astype(int)

# Clean support_tickets: flag high-delay tickets (>48h) and keep csat as nullable float
support_tickets["sla_breach_flag"] = (support_tickets["resolution_hours"] > 48).astype(int)

accounts.to_csv(clean_dir / "accounts_clean.csv", index=False)
subscriptions.to_csv(clean_dir / "subscriptions_clean.csv", index=False)
usage_logs.to_csv(clean_dir / "usage_logs_clean.csv", index=False)
support_tickets.to_csv(clean_dir / "support_tickets_clean.csv", index=False)

print("Cleaned files saved to:", clean_dir)
print("Accounts count after deduplication:", len(accounts))

avg_usage = (
    usage_logs.groupby("account_id", as_index=False)["active_users"]
    .mean()
    .rename(columns={"active_users": "avg_monthly_active_users"})
)
avg_usage["avg_monthly_active_users"] = avg_usage["avg_monthly_active_users"].round(2)

subscriptions = subscriptions.merge(avg_usage, on="account_id", how="left")
subscriptions["avg_monthly_active_users"] = subscriptions["avg_monthly_active_users"].fillna(0)
subscriptions["seat_utilization_pct"] = (
    subscriptions["avg_monthly_active_users"] / subscriptions["seats_purchased"]
).round(4)

subscriptions.to_csv(clean_dir / "subscriptions_clean.csv", index=False)



