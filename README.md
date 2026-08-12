# Bluestock Mutual Fund Analytics

An end-to-end Indian mutual fund analytics project covering data ingestion, data cleaning, SQLite-based data management, exploratory data analysis, fund performance and risk analytics, live NAV retrieval, and an interactive Power BI dashboard.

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
- T30 and B30 market participation
- Mutual fund NAV trends
- Fund-level performance rankings

The project combines Python, Pandas, NumPy, SQLite, SQL, statistical analysis, visualization, live NAV retrieval, and Microsoft Power BI into an end-to-end analytics workflow.

## Objectives

The main objectives of the project are to:

1. Clean and prepare mutual fund datasets for analysis.
2. Build a structured SQLite analytical database.
3. Perform exploratory data analysis across industry, investor, and fund-level datasets.
4. Calculate fund performance and risk metrics.
5. Compare mutual funds against benchmark indices.
6. Retrieve and validate current and historical NAV data.
7. Build a composite fund performance scorecard.
8. Develop an interactive Power BI dashboard.
9. Generate analytical insights from mutual fund industry data.

## Key Analytics

The project calculates and analyzes:

- 1-Year CAGR
- 3-Year CAGR
- 5-Year CAGR
- Sharpe Ratio
- Sortino Ratio
- Alpha
- Beta
- Maximum Drawdown
- Tracking Error
- Expense Ratio
- Benchmark Comparison
- Fund Performance Scorecard

## Technology Stack

| Area | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Database | SQLite |
| Query Language | SQL |
| Notebook Environment | Jupyter Notebook |
| Dashboard | Microsoft Power BI |
| Live NAV Data | AMFI / MFAPI |
| Version Control | Git & GitHub |

## Project Structure

```text
Bluestock-Mutual-Fund-Analytics/
│
├── bluestock_mf.db
├── requirements.txt
├── README.md
├── .gitignore
│
├── notebooks/
│   ├── Day2_SQLite_Load.ipynb
│   ├── EDA_Analysis.ipynb
│   └── Performance_Analytics.ipynb
│
├── powerbi/
│   └── Bluestock-Mutual-Fund-Analytics.pbix
│
├── reports/
│   ├── alpha_beta.csv
│   ├── data_dictionary.md
│   ├── day1_data_quality_summary.txt
│   ├── fund_cagr.csv
│   ├── fund_scorecard.csv
│   ├── max_drawdown.csv
│   ├── sharpe_ratio.csv
│   ├── sortino_ratio.csv
│   ├── tracking_error.csv
│   │
│   └── charts/
│       ├── 02_AUM_Growth.png
│       ├── 04_Category_Inflow_Heatmap.png
│       ├── 05_Age_Group_Distribution.png
│       ├── 06_SIP_Boxplot_Age.png
│       ├── 07_Gender_Distribution.png
│       ├── 08_Statewise_SIP.png
│       ├── 09_T30_B30_Distribution.png
│       ├── 11_NAV_Correlation.png
│       ├── 14_Risk_Grade.png
│       ├── 15_Return_Distribution.png
│       ├── 17_Top10_CAGR.png
│       ├── 18_Sharpe_Ratio.png
│       ├── 19_Sortino_Ratio.png
│       ├── 20_Benchmark_Comparison.png
│       └── 21_Fund_Scorecard.png
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
└── src/
    ├── data_ingestion.py
    ├── clean_investor_transactions.py
    ├── clean_nav_history.py
    ├── clean_scheme_performance.py
    └── live_nav_fetch.py


## Key Deliverables

| Deliverable | Location |
|---|---|
| SQLite Database | `bluestock_mf.db` |
| EDA Notebook | `notebooks/EDA_Analysis.ipynb` |
| Performance Notebook | `notebooks/Performance_Analytics.ipynb` |
| Advanced Analytics Notebook | `notebooks/Advanced_Analytics.ipynb` |
| SQL Schema | `sql/schema.sql` |
| SQL Queries | `sql/queries.sql` |
| Performance Reports | `reports/` |
| VaR/CVaR Report | `reports/var_cvar_report.csv` |
| Sector HHI Report | `reports/sector_hhi.csv` |
| Rolling Sharpe Chart | `reports/charts/rolling_sharpe_chart.png` |
| Fund Recommender | `src/recommender.py` |
| Master Pipeline | `src/run_pipeline.py` |
| Final PDF Report | `reports/final/Final_Report.pdf` |
| Final Presentation | `reports/final/Bluestock_MF_Presentation.pptx` |
| Power BI Dashboard | `powerbi/Bluestock-Mutual-Fund-Analytics.pbix` |

## Run the Data Pipeline

From the project root:

```bash
python3 src/run_pipeline.py
