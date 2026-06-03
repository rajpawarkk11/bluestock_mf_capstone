import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine

# ==========================================
# PATHS
# ==========================================

RAW = Path("data/raw")
PROCESSED = Path("data/processed")

PROCESSED.mkdir(exist_ok=True)

print("=" * 60)
print("STARTING DAY 2 ETL PIPELINE")
print("=" * 60)

# ==========================================
# 1. CLEAN NAV HISTORY
# ==========================================

nav = pd.read_csv(RAW / "02_nav_history.csv")

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.sort_values(
    ["amfi_code", "date"]
)

nav = nav.drop_duplicates()

nav["nav"] = nav.groupby(
    "amfi_code"
)["nav"].ffill()

nav = nav[nav["nav"] > 0]

nav.to_csv(
    PROCESSED / "clean_nav_history.csv",
    index=False
)

print("✓ NAV History Cleaned")

# ==========================================
# 2. CLEAN INVESTOR TRANSACTIONS
# ==========================================

txn = pd.read_csv(
    RAW / "08_investor_transactions.csv"
)

txn["transaction_date"] = pd.to_datetime(
    txn["transaction_date"]
)

txn["transaction_type"] = (
    txn["transaction_type"]
    .str.strip()
    .str.title()
)

valid_types = [
    "Sip",
    "Lumpsum",
    "Redemption"
]

txn = txn[
    txn["transaction_type"].isin(valid_types)
]

txn = txn[
    txn["amount_inr"] > 0
]

valid_kyc = [
    "Verified",
    "Pending"
]

txn = txn[
    txn["kyc_status"].isin(valid_kyc)
]

txn.to_csv(
    PROCESSED / "clean_investor_transactions.csv",
    index=False
)

print("✓ Investor Transactions Cleaned")

# ==========================================
# 3. CLEAN SCHEME PERFORMANCE
# ==========================================

perf = pd.read_csv(
    RAW / "07_scheme_performance.csv"
)

numeric_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

for col in numeric_cols:
    perf[col] = pd.to_numeric(
        perf[col],
        errors="coerce"
    )

perf = perf[
    perf["expense_ratio_pct"]
    .between(0.1, 2.5)
]

perf.to_csv(
    PROCESSED / "clean_scheme_performance.csv",
    index=False
)

print("✓ Scheme Performance Cleaned")

# ==========================================
# 4. COPY REMAINING DATASETS
# ==========================================

remaining_files = [
    "01_fund_master.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

for file in remaining_files:

    df = pd.read_csv(RAW / file)

    df.to_csv(
        PROCESSED / file,
        index=False
    )

print("✓ Remaining Datasets Copied")

# ==========================================
# 5. SQLITE DATABASE
# ==========================================

engine = create_engine(
    "sqlite:///data/db/bluestock_mf.db"
)

nav.to_sql(
    "fact_nav",
    engine,
    if_exists="replace",
    index=False
)

txn.to_sql(
    "fact_transactions",
    engine,
    if_exists="replace",
    index=False
)

perf.to_sql(
    "fact_performance",
    engine,
    if_exists="replace",
    index=False
)

print("✓ SQLite Database Loaded")

# ==========================================
# COMPLETE
# ==========================================

print("\n" + "=" * 60)
print("DAY 2 ETL COMPLETED SUCCESSFULLY")
print("=" * 60)