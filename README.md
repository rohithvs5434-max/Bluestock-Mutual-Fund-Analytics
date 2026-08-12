# Bluestock Mutual Fund Analytics

An end-to-end mutual fund analytics project covering data cleaning, SQL-based data management, exploratory data analysis, fund performance analytics, live NAV retrieval, and an interactive Power BI dashboard.

---

## Project Overview

This project analyzes Indian mutual fund data to understand:

- Mutual fund industry growth
- Assets Under Management (AUM)
- SIP inflows and investor participation
- Fund and category performance
- Risk and return characteristics
- Benchmark performance
- Investor demographics and transaction behavior
- Portfolio sector allocation
- Urban (T30) and emerging (B30) market participation

The project combines Python, Pandas, SQLite, SQL, statistical analysis, and Power BI into a complete analytics workflow.

---

## Objectives

The main objectives of the project are to:

1. Clean and prepare mutual fund datasets for analysis.
2. Build a structured SQLite analytical database.
3. Perform exploratory data analysis across industry, investor, and fund-level data.
4. Calculate important fund performance and risk metrics.
5. Compare mutual funds against their benchmarks.
6. Retrieve and validate current NAV data.
7. Build an interactive Power BI dashboard.
8. Generate actionable insights from mutual fund industry data.

---

## Technology Stack

| Area | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | SQLite |
| Query Language | SQL |
| Notebook Environment | Jupyter Notebook |
| Dashboard | Microsoft Power BI |
| Live Data | AMFI / MFAPI |
| Version Control | Git & GitHub |

---

## Project Structure

```text
Bluestock_MF_Analytics/
│
├── data/
│   ├── raw/
│   │   ├── 01_fund_master.csv
│   │   ├── 02_nav_history.csv
│   │   ├── 03_aum_by_fund_house.csv
│   │   ├── 04_monthly_sip_inflows.csv
│   │   ├── 05_category_inflows.csv
│   │   ├── 06_industry_folio_count.csv
│   │   ├── 07_scheme_performance.csv
│   │   ├── 08_investor_transactions.csv
│   │   ├── 09_portfolio_holdings.csv
│   │   ├── 10_benchmark_indices.csv
│   │   └── live_nav_*.csv
│   │
│   └── processed/
│       ├── clean_nav.csv
│       ├── clean_performance.csv
│       └── clean_transactions.csv
│
├── notebooks/
│   ├── Day2_SQLite_Load.ipynb
│   ├── EDA_Analysis.ipynb
│   └── Performance_Analytics.ipynb
│
├── reports/
│   ├── alpha_beta.csv
│   ├── fund_cagr.csv
│   ├── fund_scorecard.csv
│   ├── max_drawdown.csv
│   ├── sharpe_ratio.csv
│   ├── sortino_ratio.csv
│   ├── tracking_error.csv
│   └── charts/
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── src/
│   ├── clean_investor_transactions.py
│   ├── clean_nav_history.py
│   ├── clean_scheme_performance.py
│   └── live_nav_fetch.py
│
├── .gitignore
└── README.md
