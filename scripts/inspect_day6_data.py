import pandas as pd

files = [
    "data/processed/clean_nav_history.csv",
    "data/processed/clean_investor_transactions.csv",
    "data/processed/clean_scheme_performance.csv",
    "data/processed/09_portfolio_holdings.csv"
]

for file in files:
    print("\n" + "="*60)
    print(file)
    print("="*60)

    df = pd.read_csv(file)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nShape:")
    print(df.shape)

    print("\nHead:")
    print(df.head())