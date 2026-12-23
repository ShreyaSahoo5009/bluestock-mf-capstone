
-- ==========================================
-- BLUESTOCK MUTUAL FUND ANALYTICS
-- DAY 2: SQLITE STAR SCHEMA
-- ==========================================

PRAGMA foreign_keys = ON;

-- 1. FUND DIMENSION
CREATE TABLE IF NOT EXISTS dim_fund (
    amfi_code INTEGER PRIMARY KEY,
    fund_house TEXT,
    scheme_name TEXT,
    category TEXT,
    sub_category TEXT,
    plan TEXT,
    launch_date TEXT,
    benchmark TEXT,
    expense_ratio_pct REAL,
    exit_load_pct REAL,
    min_sip_amount INTEGER,
    min_lumpsum_amount INTEGER,
    fund_manager TEXT,
    risk_category TEXT,
    sebi_category_code TEXT
);

-- 2. DATE DIMENSION
CREATE TABLE IF NOT EXISTS dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date TEXT UNIQUE,
    year INTEGER,
    quarter INTEGER,
    month INTEGER,
    month_name TEXT,
    day INTEGER,
    day_of_week TEXT,
    is_weekend INTEGER
);

-- 3. NAV FACT TABLE
CREATE TABLE IF NOT EXISTS fact_nav (
    nav_id INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code INTEGER NOT NULL,
    date_key INTEGER NOT NULL,
    nav REAL NOT NULL,

    FOREIGN KEY (amfi_code)
        REFERENCES dim_fund(amfi_code),

    FOREIGN KEY (date_key)
        REFERENCES dim_date(date_key),

    UNIQUE (amfi_code, date_key)
);

-- 4. TRANSACTION FACT TABLE
CREATE TABLE IF NOT EXISTS fact_transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    investor_id TEXT NOT NULL,
    date_key INTEGER NOT NULL,
    amfi_code INTEGER NOT NULL,
    transaction_type TEXT NOT NULL,
    amount_inr REAL NOT NULL,
    state TEXT,
    city TEXT,
    city_tier TEXT,
    age_group TEXT,
    gender TEXT,
    annual_income_lakh REAL,
    payment_mode TEXT,
    kyc_status TEXT,

    FOREIGN KEY (amfi_code)
        REFERENCES dim_fund(amfi_code),

    FOREIGN KEY (date_key)
        REFERENCES dim_date(date_key)
);

-- 5. PERFORMANCE FACT TABLE
CREATE TABLE IF NOT EXISTS fact_performance (
    amfi_code INTEGER PRIMARY KEY,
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
    expense_ratio_pct REAL,
    morningstar_rating INTEGER,
    risk_grade TEXT,
    anomaly_flag INTEGER,
    anomaly_notes TEXT,

    FOREIGN KEY (amfi_code)
        REFERENCES dim_fund(amfi_code)
);

-- 6. AUM FACT TABLE
CREATE TABLE IF NOT EXISTS fact_aum (
    aum_id INTEGER PRIMARY KEY AUTOINCREMENT,
    fund_house TEXT NOT NULL,
    date_key INTEGER NOT NULL,
    aum_lakh_crore REAL NOT NULL,
    aum_crore REAL NOT NULL,
    num_schemes INTEGER NOT NULL,
    FOREIGN KEY (date_key) REFERENCES dim_date(date_key)
);
CREATE TABLE IF NOT EXISTS fact_portfolio_holdings (
    amfi_code BIGINT,
    stock_symbol TEXT,
    stock_name TEXT,
    sector TEXT,
    weight_pct FLOAT,
    market_value_cr FLOAT,
    current_price_inr FLOAT,
    portfolio_date TEXT
);

CREATE TABLE IF NOT EXISTS fact_benchmark_indices (
    date TEXT,
    index_name TEXT,
    close_value FLOAT
);

CREATE TABLE IF NOT EXISTS monthly_sip_inflows (
    month TEXT,
    sip_inflow_crore BIGINT,
    active_sip_accounts_crore FLOAT,
    new_sip_accounts_lakh FLOAT,
    sip_aum_lakh_crore FLOAT,
    yoy_growth_pct FLOAT,
    anomaly_flag BIGINT,
    anomaly_notes TEXT
);

CREATE TABLE IF NOT EXISTS category_inflows (
    month TEXT,
    category TEXT,
    net_inflow_crore FLOAT
);

CREATE TABLE IF NOT EXISTS industry_folio_count (
    month TEXT,
    total_folios_crore FLOAT,
    equity_folios_crore FLOAT,
    debt_folios_crore FLOAT,
    hybrid_folios_crore FLOAT,
    others_folios_crore FLOAT,
    reconciliation_difference FLOAT
);