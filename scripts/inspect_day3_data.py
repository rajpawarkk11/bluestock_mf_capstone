import pandas as pd

files = [
    "clean_nav_history.csv",
    "clean_investor_transactions.csv",
    "clean_scheme_performance.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "09_portfolio_holdings.csv"
]

for file in files:

    print("\n" + "="*60)
    print(file)
    print("="*60)

    df = pd.read_csv(
        f"data/processed/{file}"
    )

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nShape:")
    print(df.shape)

    print("\nHead:")
    print(df.head())