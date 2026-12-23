# BlueStock Mutual Fund Analytics — Data Dictionary

## 1. Project Overview

This document describes the datasets, database tables, column definitions, data types, and relationships used in the BlueStock Mutual Fund Analytics Capstone.

The project uses cleaned mutual fund datasets stored as CSV files and an SQLite database.

**Database:** `data/db/bluestock_mf.db`

**Cleaned datasets:** `data/processed/`

## 2. Database Schema Overview

The database contains 11 business tables.

| Table                     | Purpose                                |
| ------------------------- | -------------------------------------- |
| `dim_fund`                | Mutual fund scheme master information  |
| `dim_date`                | Date dimension for time-based analysis |
| `fact_nav`                | Historical NAV records                 |
| `fact_transactions`       | Investor transaction records           |
| `fact_performance`        | Mutual fund performance metrics        |
| `fact_aum`                | Assets under management by fund house  |
| `fact_portfolio_holdings` | Mutual fund portfolio holdings         |
| `fact_benchmark_indices`  | Historical benchmark index values      |
| `monthly_sip_inflows`     | Monthly SIP industry statistics        |
| `category_inflows`        | Mutual fund category-wise net inflows  |
| `industry_folio_count`    | Industry folio statistics              |

## 3. Dimension Tables

### 3.1 dim_fund

**Source:** `fund_master_cleaned.csv`

Contains master information about the 40 mutual fund schemes.

| Column             | Data Type | Description                                  |
| ------------------ | --------- | -------------------------------------------- |
| amfi_code          | INTEGER   | Unique AMFI scheme identifier; primary key   |
| fund_house         | TEXT      | Asset management company managing the scheme |
| scheme_name        | TEXT      | Full mutual fund scheme name                 |
| category           | TEXT      | Broad fund category, such as Equity or Debt  |
| sub_category       | TEXT      | Specific investment category                 |
| plan               | TEXT      | Scheme plan, such as Direct or Regular       |
| launch_date        | TEXT      | Scheme launch date                           |
| benchmark          | TEXT      | Benchmark index used for comparison          |
| expense_ratio_pct  | REAL      | Annual expense ratio in percentage           |
| exit_load_pct      | REAL      | Exit load percentage                         |
| min_sip_amount     | INTEGER   | Minimum SIP investment amount                |
| min_lumpsum_amount | INTEGER   | Minimum lump-sum investment amount           |
| fund_manager       | TEXT      | Name of the fund manager                     |
| risk_category      | TEXT      | Risk classification of the scheme            |
| sebi_category_code | TEXT      | SEBI category identifier                     |

### 3.2 dim_date

**Source:** `dim_date.csv`

Contains calendar attributes for time-based analysis.

| Column      | Data Type | Description                                     |
| ----------- | --------- | ----------------------------------------------- |
| date_key    | INTEGER   | Date identifier in YYYYMMDD format; primary key |
| full_date   | TEXT      | Complete calendar date                          |
| year        | INTEGER   | Calendar year                                   |
| quarter     | INTEGER   | Calendar quarter                                |
| month       | INTEGER   | Month number                                    |
| month_name  | TEXT      | Month name                                      |
| day         | INTEGER   | Day of the month                                |
| day_of_week | TEXT      | Name of the weekday                             |
| is_weekend  | INTEGER   | Weekend indicator: 1 = weekend, 0 = weekday     |

## 4. Fact Tables

### 4.1 fact_nav

**Source:** `nav_history_cleaned.csv`

Contains historical Net Asset Value records for mutual fund schemes.

| Column    | Data Type | Description                                   |
| --------- | --------- | --------------------------------------------- |
| nav_id    | INTEGER   | Auto-generated record identifier; primary key |
| amfi_code | INTEGER   | Scheme identifier; foreign key to dim_fund    |
| date_key  | INTEGER   | Date identifier; foreign key to dim_date      |
| nav       | REAL      | Net Asset Value per unit                      |

### 4.2 fact_transactions

**Source:** `investor_transactions_cleaned.csv`

Contains investor-level mutual fund transactions.

| Column             | Data Type | Description                                        |
| ------------------ | --------- | -------------------------------------------------- |
| transaction_id     | INTEGER   | Auto-generated transaction identifier; primary key |
| investor_id        | TEXT      | Investor identifier                                |
| date_key           | INTEGER   | Transaction date key; foreign key to dim_date      |
| amfi_code          | INTEGER   | Scheme identifier; foreign key to dim_fund         |
| transaction_type   | TEXT      | SIP, Lumpsum, or Redemption                        |
| amount_inr         | REAL      | Transaction amount in Indian rupees                |
| state              | TEXT      | Investor's state                                   |
| city               | TEXT      | Investor's city                                    |
| city_tier          | TEXT      | City classification                                |
| age_group          | TEXT      | Investor age category                              |
| gender             | TEXT      | Investor gender category                           |
| annual_income_lakh | REAL      | Annual income in lakh rupees                       |
| payment_mode       | TEXT      | Transaction payment method                         |
| kyc_status         | TEXT      | KYC status: Verified or Pending                    |

### 4.3 fact_performance

**Source:** `scheme_performance_cleaned.csv`

Contains scheme-level historical performance and risk metrics.

| Column             | Data Type | Description                                         |
| ------------------ | --------- | --------------------------------------------------- |
| amfi_code          | INTEGER   | Scheme identifier; primary and foreign key          |
| return_1yr_pct     | REAL      | One-year return percentage                          |
| return_3yr_pct     | REAL      | Three-year return percentage                        |
| return_5yr_pct     | REAL      | Five-year return percentage                         |
| benchmark_3yr_pct  | REAL      | Benchmark's three-year return percentage            |
| alpha              | REAL      | Risk-adjusted excess return measure                 |
| beta               | REAL      | Measure of sensitivity to market movements          |
| sharpe_ratio       | REAL      | Risk-adjusted return using total volatility         |
| sortino_ratio      | REAL      | Risk-adjusted return using downside volatility      |
| std_dev_ann_pct    | REAL      | Annualised standard deviation percentage            |
| max_drawdown_pct   | REAL      | Maximum observed peak-to-trough decline             |
| aum_crore          | REAL      | Assets under management in crore rupees             |
| expense_ratio_pct  | REAL      | Annual expense ratio percentage                     |
| morningstar_rating | INTEGER   | Morningstar rating                                  |
| risk_grade         | TEXT      | Risk classification grade                           |
| anomaly_flag       | INTEGER   | Indicates whether the record was flagged for review |
| anomaly_notes      | TEXT      | Explanation of the anomaly, if available            |

### 4.4 fact_aum

**Source:** `aum_by_fund_house_cleaned.csv`

Contains periodic assets under management information by fund house.

| Column         | Data Type | Description                                   |
| -------------- | --------- | --------------------------------------------- |
| aum_id         | INTEGER   | Auto-generated record identifier; primary key |
| fund_house     | TEXT      | Asset management company                      |
| date_key       | INTEGER   | Snapshot date key; foreign key to dim_date    |
| aum_lakh_crore | REAL      | AUM expressed in lakh crore rupees            |
| aum_crore      | REAL      | AUM expressed in crore rupees                 |
| num_schemes    | INTEGER   | Number of schemes managed by the fund house   |

### 4.5 fact_portfolio_holdings

**Source:** `portfolio_holdings_cleaned.csv`

Contains stock-level portfolio holdings of mutual fund schemes.

| Column            | Data Type | Description                        |
| ----------------- | --------- | ---------------------------------- |
| amfi_code         | BIGINT    | Mutual fund scheme identifier      |
| stock_symbol      | TEXT      | Stock exchange symbol              |
| stock_name        | TEXT      | Company name                       |
| sector            | TEXT      | Industry sector                    |
| weight_pct        | FLOAT     | Percentage weight in the portfolio |
| market_value_cr   | FLOAT     | Market value in crore rupees       |
| current_price_inr | FLOAT     | Current stock price in rupees      |
| portfolio_date    | TEXT      | Portfolio reporting date           |

### 4.6 fact_benchmark_indices

**Source:** `benchmark_indices_cleaned.csv`

Contains historical closing values of benchmark indices.

| Column      | Data Type | Description          |
| ----------- | --------- | -------------------- |
| date        | TEXT      | Observation date     |
| index_name  | TEXT      | Benchmark index name |
| close_value | FLOAT     | Closing index value  |

## 5. Supplementary Industry Tables

### 5.1 monthly_sip_inflows

**Source:** `monthly_sip_inflows_cleaned.csv`

Contains monthly SIP investment statistics.

| Column                    | Data Type | Description                               |
| ------------------------- | --------- | ----------------------------------------- |
| month                     | TEXT      | Reporting month                           |
| sip_inflow_crore          | BIGINT    | Monthly SIP inflow in crore rupees        |
| active_sip_accounts_crore | FLOAT     | Active SIP accounts in crore              |
| new_sip_accounts_lakh     | FLOAT     | New SIP accounts in lakh                  |
| sip_aum_lakh_crore        | FLOAT     | SIP assets under management in lakh crore |
| yoy_growth_pct            | FLOAT     | Year-over-year SIP growth percentage      |
| anomaly_flag              | BIGINT    | Indicates a flagged observation           |
| anomaly_notes             | TEXT      | Explanation of the anomaly, if available  |

### 5.2 category_inflows

**Source:** `category_inflows_cleaned.csv`

Contains category-wise monthly net inflows.

| Column           | Data Type | Description                |
| ---------------- | --------- | -------------------------- |
| month            | TEXT      | Reporting month            |
| category         | TEXT      | Mutual fund category       |
| net_inflow_crore | FLOAT     | Net inflow in crore rupees |

### 5.3 industry_folio_count

**Source:** `industry_folio_count_cleaned.csv`

Contains industry-level investor folio statistics.

| Column                    | Data Type | Description                                               |
| ------------------------- | --------- | --------------------------------------------------------- |
| month                     | TEXT      | Reporting month                                           |
| total_folios_crore        | FLOAT     | Total folios in crore                                     |
| equity_folios_crore       | FLOAT     | Equity folios in crore                                    |
| debt_folios_crore         | FLOAT     | Debt folios in crore                                      |
| hybrid_folios_crore       | FLOAT     | Hybrid folios in crore                                    |
| others_folios_crore       | FLOAT     | Other-category folios in crore                            |
| reconciliation_difference | FLOAT     | Difference between total folios and the sum of components |

## 6. Relationships and Keys

The core database follows a dimensional modelling approach.

- `dim_fund.amfi_code` is referenced by `fact_nav`, `fact_transactions`, and `fact_performance`.
- `dim_date.date_key` is referenced by `fact_nav`, `fact_transactions`, and `fact_aum`.
- `fact_nav` contains a unique scheme-date combination.
- `fact_performance.amfi_code` is both its primary key and a foreign key to `dim_fund`.

The supplementary industry tables are stored separately and do not currently have explicit foreign key constraints.

## 7. Data Cleaning and Quality Notes

- Original raw CSV files were preserved separately from cleaned datasets.
- Dates were standardised for consistent time-based analysis.
- NAV records were sorted and checked for duplicate scheme-date combinations and non-positive values.
- No artificial NAV observations were created for weekends or holidays.
- Transaction types were standardised to SIP, Lumpsum, and Redemption.
- Transaction amounts were validated as positive.
- KYC statuses were standardised to Verified and Pending.
- Missing initial SIP year-over-year growth values were preserved.
- Performance anomalies were flagged for review rather than automatically deleted.
- Portfolio holding weights were checked for approximate reconciliation to 100%.
- Folio reconciliation differences were retained for transparency.

## 8. Known Limitations

- Some source datasets have different reporting periods and frequencies.
- Scheme performance figures are supplied as source data and may not reconcile with returns independently calculated from NAV.
- Benchmark returns in the analytical SQL query are cumulative over the available observation period, not annualised.
- Sector-level portfolio market values aggregate across fund-holding records; the same stock can appear in multiple funds.
- Supplementary tables were loaded separately and do not currently have explicit primary key or foreign key constraints.
- The SQLite `sqlite_sequence` table is an internal SQLite table and is not part of the business dataset.

## 9. Database Summary

The SQLite database contains 11 business tables and 89,141 total records, including dimension, transaction, NAV, performance, AUM, portfolio, benchmark, and industry statistics.

All 11 table row counts were verified against the expected cleaned data, and the core foreign key integrity check returned no violations.
