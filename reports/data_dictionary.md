# Mutual Fund Analytics Data Dictionary

## 01_fund_master

* amfi_code: Unique AMFI scheme code
* fund_house: Mutual fund company
* scheme_name: Scheme name
* category: Equity/Debt
* sub_category: Detailed category
* plan: Direct/Regular
* launch_date: Fund launch date
* benchmark: Benchmark index
* expense_ratio_pct: Expense ratio percentage
* exit_load_pct: Exit load percentage
* fund_manager: Fund manager
* risk_category: Risk classification

## 02_nav_history

* amfi_code: Scheme code
* date: NAV date
* nav: Net Asset Value

## 08_investor_transactions

* investor_id: Unique investor ID
* transaction_date: Transaction date
* transaction_type: SIP/Lumpsum/Redemption
* amount_inr: Transaction amount
* state: Investor state
* city: Investor city
* kyc_status: Verification status

## 07_scheme_performance

* return_1yr_pct: 1 year return
* return_3yr_pct: 3 year return
* return_5yr_pct: 5 year return
* alpha: Alpha metric
* beta: Beta metric
* sharpe_ratio: Sharpe ratio
* expense_ratio_pct: Expense ratio
* aum_crore: Assets under management
