
-- 1. Top 5 mutual funds by AUM
SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;


-- 2. Average NAV per month
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d
    ON n.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- 3. Monthly SIP inflows and YoY growth
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;


-- 4. Investor transactions by state
SELECT
    state,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;


-- 5. Funds with expense ratio below 1%
SELECT
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct ASC;


-- 6. Top 5 funds by 3-year returns
SELECT
    f.scheme_name,
    f.fund_house,
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.return_3yr_pct DESC
LIMIT 5;


-- 7. Transaction amount by transaction type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;


-- 8. Portfolio allocation by sector
SELECT
    sector,
    COUNT(*) AS holding_records,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM fact_portfolio_holdings
GROUP BY sector
ORDER BY total_market_value_cr DESC;


-- 9. Benchmark index returns over the available period
WITH first_last AS (
    SELECT
        index_name,
        MIN(date) AS first_date,
        MAX(date) AS last_date
    FROM fact_benchmark_indices
    GROUP BY index_name
)
SELECT
    b.index_name,
    b.first_date,
    b.last_date,
    ROUND(first_value.close_value, 2) AS starting_value,
    ROUND(last_value.close_value, 2) AS ending_value,
    ROUND(
        (last_value.close_value - first_value.close_value)
        * 100.0 / first_value.close_value,
        2
    ) AS return_pct
FROM first_last b
JOIN fact_benchmark_indices first_value
    ON b.index_name = first_value.index_name
    AND b.first_date = first_value.date
JOIN fact_benchmark_indices last_value
    ON b.index_name = last_value.index_name
    AND b.last_date = last_value.date
ORDER BY return_pct DESC;


-- 10. Investor distribution by KYC status
SELECT
    kyc_status,
    COUNT(DISTINCT investor_id) AS investor_count,
    COUNT(*) AS transaction_count
FROM fact_transactions
GROUP BY kyc_status;
