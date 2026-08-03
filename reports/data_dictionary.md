# Bluestock Fintech – Mutual Fund Analytics Platform
# Data Dictionary

## Project
Mutual Fund Analytics Platform

## Database
SQLite

---

# 1. Dimension Table: dim_fund

| Column | Data Type | Description | Source |
|---------|-----------|-------------|--------|
| amfi_code | TEXT | Unique AMFI Scheme Code | 01_fund_master.csv |
| scheme_name | TEXT | Mutual Fund Scheme Name | 01_fund_master.csv |
| fund_house | TEXT | Asset Management Company | 01_fund_master.csv |
| category | TEXT | Mutual Fund Category | 01_fund_master.csv |
| plan | TEXT | Direct / Regular Plan | 01_fund_master.csv |
| expense_ratio_pct | REAL | Expense Ratio (%) | 07_scheme_performance.csv |
| risk_grade | TEXT | Risk Category | 07_scheme_performance.csv |

---

# 2. Fact Table: fact_nav

| Column | Data Type | Description | Source |
|---------|-----------|-------------|--------|
| amfi_code | TEXT | Mutual Fund Identifier | clean_nav.csv |
| full_date | DATE | NAV Date | clean_nav.csv |
| nav | REAL | Net Asset Value | clean_nav.csv |

---

# 3. Fact Table: fact_transactions

| Column | Data Type | Description | Source |
|---------|-----------|-------------|--------|
| transaction_id | TEXT | Unique Transaction ID | clean_transactions.csv |
| investor_id | TEXT | Investor Identifier | clean_transactions.csv |
| amfi_code | TEXT | Mutual Fund Code | clean_transactions.csv |
| transaction_date | DATE | Transaction Date | clean_transactions.csv |
| transaction_type | TEXT | SIP / Lumpsum / Redemption | clean_transactions.csv |
| amount_inr | REAL | Transaction Amount (₹) | clean_transactions.csv |
| state | TEXT | Investor State | clean_transactions.csv |
| city | TEXT | Investor City | clean_transactions.csv |
| age_group | TEXT | Investor Age Group | clean_transactions.csv |
| gender | TEXT | Investor Gender | clean_transactions.csv |
| kyc_status | TEXT | KYC Verification Status | clean_transactions.csv |

---

# 4. Fact Table: fact_performance

| Column | Data Type | Description | Source |
|---------|-----------|-------------|--------|
| amfi_code | TEXT | Mutual Fund Identifier | clean_performance.csv |
| return_1yr_pct | REAL | One-Year Return (%) | clean_performance.csv |
| return_3yr_pct | REAL | Three-Year Return (%) | clean_performance.csv |
| return_5yr_pct | REAL | Five-Year Return (%) | clean_performance.csv |
| benchmark_3yr_pct | REAL | Benchmark Return (%) | clean_performance.csv |
| alpha | REAL | Alpha | clean_performance.csv |
| beta | REAL | Beta | clean_performance.csv |
| sharpe_ratio | REAL | Sharpe Ratio | clean_performance.csv |
| sortino_ratio | REAL | Sortino Ratio | clean_performance.csv |
| std_dev_ann_pct | REAL | Annual Standard Deviation | clean_performance.csv |
| max_drawdown_pct | REAL | Maximum Drawdown (%) | clean_performance.csv |
| aum_crore | REAL | Assets Under Management (₹ Crore) | clean_performance.csv |
| expense_ratio_pct | REAL | Expense Ratio (%) | clean_performance.csv |
| morningstar_rating | INTEGER | Morningstar Rating | clean_performance.csv |
| risk_grade | TEXT | Risk Grade | clean_performance.csv |

---

# Business Definitions

### AMFI Code
Unique identifier assigned to every mutual fund scheme by AMFI.

### NAV
Net Asset Value of one mutual fund unit on a specific date.

### AUM
Assets Under Management in crore rupees.

### Alpha
Measures excess return over the benchmark.

### Beta
Measures volatility relative to the benchmark.

### Sharpe Ratio
Risk-adjusted return.

### Sortino Ratio
Downside risk-adjusted return.

### Expense Ratio
Annual fund management fee charged to investors.

### KYC Status
Know Your Customer verification status.

---

# Data Sources

- 01_fund_master.csv
- 02_nav_history.csv
- 03_aum_by_fund_house.csv
- 07_scheme_performance.csv
- 08_investor_transactions.csv

---

Prepared for:
Bluestock Fintech – Mutual Fund Analytics Capstone