-- BLUESTOCK FINTECH
-- DAY 2 - SQLITE STAR SCHEMA

PRAGMA foreign_keys = ON;

-- DIMENSION TABLE : FUND
CREATE TABLE IF NOT EXISTS dim_fund (

    amfi_code TEXT PRIMARY KEY,

    scheme_name TEXT NOT NULL,

    fund_house TEXT,

    category TEXT,

    plan TEXT,

    expense_ratio_pct REAL,

    risk_grade TEXT

);

-- DIMENSION TABLE : DATE
CREATE TABLE IF NOT EXISTS dim_date (

    date_id INTEGER PRIMARY KEY AUTOINCREMENT,

    full_date DATE UNIQUE,

    year INTEGER,

    month INTEGER,

    month_name TEXT,

    quarter INTEGER,

    weekday TEXT,

    is_weekend INTEGER

);

-- FACT TABLE : NAV
CREATE TABLE IF NOT EXISTS fact_nav (

    nav_id INTEGER PRIMARY KEY AUTOINCREMENT,

    amfi_code TEXT NOT NULL,

    full_date DATE NOT NULL,

    nav REAL,

    FOREIGN KEY (amfi_code)
        REFERENCES dim_fund(amfi_code)

);

-- FACT TABLE : TRANSACTIONS
CREATE TABLE IF NOT EXISTS fact_transactions (

    transaction_id TEXT PRIMARY KEY,

    investor_id TEXT,

    amfi_code TEXT,

    transaction_date DATE,

    transaction_type TEXT,

    amount_inr REAL,

    state TEXT,

    city TEXT,

    age_group TEXT,

    gender TEXT,

    kyc_status TEXT,

    FOREIGN KEY (amfi_code)
        REFERENCES dim_fund(amfi_code)

);

-- FACT TABLE : PERFORMANCE
CREATE TABLE IF NOT EXISTS fact_performance (

    performance_id INTEGER PRIMARY KEY AUTOINCREMENT,

    amfi_code TEXT,

    return_1yr_pct REAL,

    return_3yr_pct REAL,

    return_5yr_pct REAL,

    benchmark_3yr_pct REAL,

    alpha REAL,

    beta REAL,

    sharpe_ratio REAL,

    sortino_ratio REAL,

    std_dev_ann_pct REAL,

    max_drawdown_pct REAL,

    aum_crore REAL,

    morningstar_rating INTEGER,

    FOREIGN KEY (amfi_code)
        REFERENCES dim_fund(amfi_code)

);

--FACT TABLE : AUM
CREATE TABLE IF NOT EXISTS fact_aum (

    aum_id INTEGER PRIMARY KEY AUTOINCREMENT,

    fund_house TEXT,

    year INTEGER,

    quarter INTEGER,

    aum_crore REAL

);

--INDEXES
CREATE INDEX IF NOT EXISTS idx_nav_amfi
ON fact_nav(amfi_code);

CREATE INDEX IF NOT EXISTS idx_nav_date
ON fact_nav(full_date);

CREATE INDEX IF NOT EXISTS idx_txn_amfi
ON fact_transactions(amfi_code);

CREATE INDEX IF NOT EXISTS idx_txn_date
ON fact_transactions(transaction_date);

CREATE INDEX IF NOT EXISTS idx_perf_amfi
ON fact_performance(amfi_code);