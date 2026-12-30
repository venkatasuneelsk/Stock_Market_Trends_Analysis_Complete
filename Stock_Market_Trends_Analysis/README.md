# Stock Market Trends Analysis

End-to-end Indian equity analytics pipeline built with **Python (Pandas, yfinance)**, **MariaDB / SQL**, and **Power BI** exports.

## Folder Structure
```text
Stock_Market_Trends_Analysis/
├── notebooks/
│   └── stock_market_pipeline.py
├── sql/
│   └── stock_market_queries.sql
├── dataset/
│   ├── raw/
│   └── processed/
├── dashboard/
│   └── powerbi_data/
├── outputs/
│   └── charts/
└── README.md
```

## Key Findings (6,170 Cleaned Daily Records)
- **Top Return & Lowest Max Drawdown:** ICICI Bank (+132.04%, -20.73% max drawdown)
- **Highest Liquidity:** HDFC Bank (29.02M avg daily volume)
- **Deepest Drawdown:** TCS (-53.39%); **Lowest Return:** Infosys (-33.06%)

## Charts
![Cumulative Returns](outputs/charts/cumulative_returns.png)
![Correlation Matrix](outputs/charts/stock_correlation.png)
![Risk Metrics](outputs/charts/risk_metrics.png)
