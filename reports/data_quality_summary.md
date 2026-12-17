# Data Quality Summary – Mutual Fund Analytics Capstone

## 1. Dataset Overview

Total datasets inspected: 10
All 10 CSV files loaded successfully using Pandas.
No CSV parsing errors were encountered.
Dataset dimensions, column names, data types, first five records, missing values and duplicate records were inspected.

## 2. Fund Master Exploration

Total mutual fund schemes: 40
Unique fund houses: 10
Main categories: Equity and Debt
Sub-categories: 12
Risk categories: 5

## 3. AMFI Code Validation

Unique AMFI codes in fund master: 40
Unique AMFI codes in NAV history: 40
Fund codes missing in NAV history: 0
Extra codes in NAV history: 0

All 40 fund schemes successfully matched between the fund master and NAV history.

## 4. Data Quality Observations

The monthly SIP dataset contains 12 missing values in year-on-year growth, corresponding to its initial 12 months.
Some unusually high or inconsistent values were observed in SIP inflows and account statistics.
Investor transaction data contains weekend transaction dates and some SIP amounts below the stated minimum SIP amount.
Portfolio holdings for six debt funds are unavailable.
Some portfolio market values and stock prices appear inconsistent and require further verification.
Fund performance figures do not consistently reconcile with returns calculated from NAV history.

## 5. Conclusion

All 10 datasets were successfully ingested and inspected. AMFI scheme code validation confirmed complete matching between the fund master and NAV history. Identified anomalies and missing values will be documented and handled carefully during subsequent data cleaning and analysis.
