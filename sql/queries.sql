-- Query 1: Top 5 funds by AUM

SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;


-- Query 2: Average NAV by fund

SELECT
    f.scheme_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_fund f
    ON n.amfi_code = f.amfi_code
GROUP BY f.scheme_name
ORDER BY average_nav DESC;


-- Query 3: Monthly average NAV

SELECT
    strftime('%Y-%m', full_date) AS month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;


-- Query 4: Transactions by state

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;


-- Query 5: Funds with expense ratio below 1%

SELECT
    f.scheme_name,
    f.fund_house,
    f.expense_ratio_pct
FROM dim_fund f
WHERE f.expense_ratio_pct < 1
ORDER BY f.expense_ratio_pct;


-- Query 6: Average 3-year return by fund house

SELECT
    f.fund_house,
    ROUND(AVG(p.return_3yr_pct), 2) AS average_3yr_return
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
GROUP BY f.fund_house
ORDER BY average_3yr_return DESC;


-- Query 7: Top 10 investors by total investment

SELECT
    investor_id,
    ROUND(SUM(amount_inr), 2) AS total_investment
FROM fact_transactions
GROUP BY investor_id
ORDER BY total_investment DESC
LIMIT 10;


-- Query 8: Transaction type distribution

SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_transactions DESC;


-- Query 9: Top 10 funds by Sharpe ratio

SELECT
    f.scheme_name,
    p.sharpe_ratio
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.sharpe_ratio DESC
LIMIT 10;


-- Query 10: Average transaction amount by KYC status

SELECT
    kyc_status,
    COUNT(*) AS transactions,
    ROUND(AVG(amount_inr), 2) AS average_amount
FROM fact_transactions
GROUP BY kyc_status
ORDER BY average_amount DESC;
