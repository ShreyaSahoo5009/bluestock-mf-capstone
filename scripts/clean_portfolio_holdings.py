
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / \
    "1788499982117-e3d6ab98-09_portfolio_holdings.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / \
    "processed" / "portfolio_holdings_cleaned.csv"

df = pd.read_csv(INPUT_FILE)

original_rows = len(df)

# Convert data types
df["amfi_code"] = pd.to_numeric(
    df["amfi_code"], errors="raise"
).astype(int)

df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"], errors="coerce"
)

numeric_columns = [
    "weight_pct",
    "market_value_cr",
    "current_price_inr"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Standardise text fields
text_columns = ["stock_symbol", "stock_name", "sector"]

for column in text_columns:
    df[column] = df[column].str.strip()

# Remove duplicate fund-stock-date records
df = df.drop_duplicates(
    subset=["amfi_code", "stock_symbol", "portfolio_date"]
)

# Sort records
df = df.sort_values(
    ["amfi_code", "weight_pct"],
    ascending=[True, False]
).reset_index(drop=True)

# Validate
assert df["portfolio_date"].notna().all()
assert df["stock_symbol"].notna().all()
assert df["stock_name"].notna().all()
assert df["sector"].notna().all()

assert (df["weight_pct"] > 0).all()
assert (df["weight_pct"] <= 100).all()
assert (df["market_value_cr"] > 0).all()
assert (df["current_price_inr"] > 0).all()

# Check portfolio weight totals
weight_totals = df.groupby("amfi_code")["weight_pct"].sum()

assert weight_totals.between(99, 101).all(), (
    "Portfolio weights outside acceptable range"
)

# Save cleaned dataset
df.to_csv(
    OUTPUT_FILE,
    index=False,
    date_format="%Y-%m-%d"
)

print("Portfolio holdings cleaning completed!")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Unique funds:", df["amfi_code"].nunique())
print("Unique stocks:", df["stock_symbol"].nunique())
print("Missing values:", df.isnull().sum().sum())
print(
    "Duplicate fund-stock-date records:",
    df.duplicated(
        subset=["amfi_code", "stock_symbol", "portfolio_date"]
    ).sum()
)
print("Minimum portfolio weight total:", weight_totals.min())
print("Maximum portfolio weight total:", weight_totals.max())
print("Saved to:", OUTPUT_FILE)
