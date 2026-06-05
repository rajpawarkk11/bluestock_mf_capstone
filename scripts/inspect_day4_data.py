import pandas as pd

nav = pd.read_csv(
    "data/processed/clean_nav_history.csv"
)

benchmark = pd.read_csv(
    "data/processed/10_benchmark_indices.csv"
)

perf = pd.read_csv(
    "data/processed/clean_scheme_performance.csv"
)

print("="*60)
print("NAV")
print("="*60)

print(nav.columns.tolist())
print(nav.shape)
print(nav.head())

print("\n" + "="*60)
print("BENCHMARK")
print("="*60)

print(benchmark.columns.tolist())
print(benchmark.shape)
print(benchmark.head())

print("\n" + "="*60)
print("PERFORMANCE")
print("="*60)

print(perf.columns.tolist())
print(perf.shape)
print(perf.head())