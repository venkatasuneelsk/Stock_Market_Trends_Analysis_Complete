-- Stock Market Trends Analysis - MariaDB Queries
CREATE DATABASE IF NOT EXISTS stock_market_db;
USE stock_market_db;

-- 1. Best-Performing Stocks (Latest Date per Ticker)
WITH latest_rows AS (
    SELECT
        Ticker,
        Company,
        Cumulative_Return,
        Date,
        ROW_NUMBER() OVER (PARTITION BY Ticker ORDER BY Date DESC) AS rn
    FROM stock_prices
)
SELECT
    Ticker,
    Company,
    ROUND(Cumulative_Return, 2) AS Total_Return_Percent,
    Date
FROM latest_rows
WHERE rn = 1
ORDER BY Total_Return_Percent DESC;

-- 2. Average Annualized Volatility
SELECT
    Ticker,
    Company,
    ROUND(AVG(Volatility_20), 2) AS Average_Annualized_Volatility
FROM stock_prices
GROUP BY Ticker, Company
ORDER BY Average_Annualized_Volatility DESC;

-- 3. Trading Volume Summary
SELECT
    Ticker,
    Company,
    ROUND(AVG(Volume), 0) AS Average_Daily_Volume,
    MAX(Volume) AS Highest_Daily_Volume
FROM stock_prices
GROUP BY Ticker, Company
ORDER BY Average_Daily_Volume DESC;

-- 4. Maximum Drawdown
SELECT
    Ticker,
    Company,
    ROUND(MIN(Drawdown), 2) AS Maximum_Drawdown_Percent
FROM stock_prices
GROUP BY Ticker, Company
ORDER BY Maximum_Drawdown_Percent ASC;

-- 5. Stocks Trading Above 50-Day MA (Latest Date)
WITH latest_rows AS (
    SELECT
        Ticker,
        Company,
        Date,
        Close,
        MA_50,
        ROW_NUMBER() OVER (PARTITION BY Ticker ORDER BY Date DESC) AS rn
    FROM stock_prices
)
SELECT
    Ticker,
    Company,
    Date,
    ROUND(Close, 2) AS Latest_Close,
    ROUND(MA_50, 2) AS Moving_Average_50,
    ROUND(Close - MA_50, 2) AS Price_Difference,
    ROUND(((Close - MA_50) / MA_50) * 100, 2) AS Pct_Above_MA50
FROM latest_rows
WHERE rn = 1
  AND MA_50 IS NOT NULL
  AND Close > MA_50
ORDER BY Price_Difference DESC;
