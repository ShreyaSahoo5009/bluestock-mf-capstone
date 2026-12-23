
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / \
    "1788499983024-b042c300-01_fund_master.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "fund_master_cleaned.csv"

df = pd.read_csv(INPUT_FILE)

original_rows = len(df)

# Convert data types
df["amfi_code"] = pd.to_numeric(df["amfi_code"], errors="raise").astype(int)
df["launch_date"] = pd.to_datetime(df["launch_date"], errors="coerce")

numeric_columns = [
    "expense_ratio_pct",
    "exit_load_pct",
    "min_sip_amount",
    "min_lumpsum_amount"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove duplicate AMFI codes, if any
df = df.drop_duplicates(subset=["amfi_code"])

# Sort by AMFI code
df = df.sort_values("amfi_code").reset_index(drop=True)

# Validate important fields
required_columns = ["amfi_code", "fund_house", "scheme_name"]

assert df[required_columns].notna().all().all(), "Missing required values"
assert df["amfi_code"].is_unique, "Duplicate AMFI codes found"
assert df["launch_date"].notna().all(), "Invalid launch dates found"
assert (df["expense_ratio_pct"] >= 0).all(), "Invalid expense ratios found"
assert (df["min_sip_amount"] >= 0).all(), "Invalid minimum SIP amounts found"
assert (df["min_lumpsum_amount"] >= 0).all(
), "Invalid minimum lumpsum amounts found"

# Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False, date_format="%Y-%m-%d")

print("Fund master cleaning completed!")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Columns:", len(df.columns))
print("Duplicate AMFI codes:", df["amfi_code"].duplicated().sum())
print("Missing values:", df.isnull().sum().sum())
print("Unique fund houses:", df["fund_house"].nunique())
print("Saved to:", OUTPUT_FILE)
