import pandas as pd

print("="*60)
print("INVESTOR TRANSACTIONS")
print("="*60)

txn = pd.read_csv("data/raw/08_investor_transactions.csv")

print("\nColumns:")
print(txn.columns.tolist())

print("\nShape:")
print(txn.shape)

print("\nHead:")
print(txn.head())


print("\n" + "="*60)
print("SCHEME PERFORMANCE")
print("="*60)

perf = pd.read_csv("data/raw/07_scheme_performance.csv")

print("\nColumns:")
print(perf.columns.tolist())

print("\nShape:")
print(perf.shape)

print("\nHead:")
print(perf.head())