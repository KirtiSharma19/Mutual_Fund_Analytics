-- Query 1
SELECT COUNT(*)
FROM dim_fund;

-- Query 2
SELECT COUNT(*)
FROM fact_nav;

-- Query 3
SELECT COUNT(*)
FROM fact_performance;

-- Query 4
SELECT COUNT(*)
FROM fact_transaction;

-- Query 5
SELECT AVG(nav)
FROM fact_nav;

-- Query 6
SELECT MAX(nav)
FROM fact_nav;

-- Query 7
SELECT MIN(nav)
FROM fact_nav;

-- Query 8
SELECT
category,
COUNT(*)
FROM dim_fund
GROUP BY category;

-- Query 9
SELECT
risk_category,
COUNT(*)
FROM dim_fund
GROUP BY risk_category;

-- Query 10
SELECT
scheme_name,
expense_ratio_pct
FROM dim_fund
ORDER BY expense_ratio_pct DESC
LIMIT 5;