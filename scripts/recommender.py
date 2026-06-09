import pandas as pd

performance = pd.read_csv(
    "data/processed/clean_scheme_performance.csv"
)

risk = input(
    "Enter Risk Appetite (Low / Moderate / High): "
)

funds = performance[
    performance["risk_grade"]
    .str.contains(
        risk,
        case=False,
        na=False
    )
]

recommendations = (
    funds.sort_values(
        "sharpe_ratio",
        ascending=False
    )
    .head(3)
)

print("\nTop 3 Recommended Funds\n")

print(
    recommendations[
        [
            "scheme_name",
            "risk_grade",
            "sharpe_ratio",
            "return_3yr_pct"
        ]
    ]
)