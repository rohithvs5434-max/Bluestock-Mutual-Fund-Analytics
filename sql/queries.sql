-- ==========================================================
-- Query 1 : Top 5 Funds by AUM
SELECT
    scheme_name,
    fund_house,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- Query 2 : Average NAV by AMFI Code
SELECT
    amfi_code,
    ROUND(AVG(nav),2) AS average_nav
FROM fact_nav
GROUP BY amfi_code
ORDER BY average_nav DESC;

-- Query 3 : Monthly Average NAV
SELECT
    strftime('%Y-%m', full_date) AS month,
    ROUND(AVG(nav),2) AS avg_nav
FROM fact_nav
GROUP BY month
ORDER BY month;

-- Query 4 : Transactions by State
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr),2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;

-- Query 5 : Funds with Expense Ratio < 1%
SELECT
    scheme_name,
    expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;

-- Query 6 : Average Return by Fund House
SELECT
    fund_house,
    ROUND(AVG(return_3yr_pct),2) AS avg_return
FROM fact_performance
GROUP BY fund_house
ORDER BY avg_return DESC;

-- Query 7 : Top 10 Investors by Investment
SELECT
    investor_id,
    ROUND(SUM(amount_inr),2) AS investment
FROM fact_transactions
GROUP BY investor_id
ORDER BY investment DESC
LIMIT 10;

-- Query 8 : Transaction Type Distribution
SELECT
    transaction_type,
    COUNT(*) AS total
FROM fact_transactions
GROUP BY transaction_type;

-- Query 9 : Highest Sharpe Ratio
SELECT
    scheme_name,
    sharpe_ratio
FROM fact_performance
ORDER BY sharpe_ratio DESC
LIMIT 10;

-- Query 10 : Average Transaction Amount by KYC Status
SELECT
    kyc_status,
    ROUND(AVG(amount_inr),2) AS average_amount
FROM fact_transactions
GROUP BY kyc_status;