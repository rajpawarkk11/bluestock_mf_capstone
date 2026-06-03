-- 1 Top 5 Funds by AUM
SELECT scheme_name, aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2 Average NAV
SELECT AVG(nav)
FROM fact_nav;

-- 3 Transactions by State
SELECT state, COUNT(*)
FROM fact_transactions
GROUP BY state;

-- 4 SIP Transactions
SELECT COUNT(*)
FROM fact_transactions
WHERE transaction_type='Sip';

-- 5 Redemption Transactions
SELECT COUNT(*)
FROM fact_transactions
WHERE transaction_type='Redemption';

-- 6 Funds Expense Ratio < 1%
SELECT scheme_name
FROM fact_performance
WHERE expense_ratio_pct < 1;

-- 7 Average Expense Ratio
SELECT AVG(expense_ratio_pct)
FROM fact_performance;

-- 8 Top Performing Funds
SELECT scheme_name, return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 5;

-- 9 Average AUM
SELECT AVG(aum_crore)
FROM fact_performance;

-- 10 Count Funds by Category
SELECT category, COUNT(*)
FROM fact_performance
GROUP BY category;
