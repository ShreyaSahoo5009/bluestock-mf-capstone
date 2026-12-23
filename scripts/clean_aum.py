
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / \
    "1788499984134-b0cbf625-03_aum_by_fund_house.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / \
    "processed" / "aum_by_fund_house_cleaned.csv"

df = pd.read_csv(INPUT_FILE)

original_rows = len(df)

# Convert columns to appropriate data types
df["date"] = pd.to_datetime(df["date"], errors="coerce")

numeric_columns = [
    "aum_lakh_crore",
    "aum_crore",
    "num_schemes"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove duplicate date-fund house combinations
df = df.drop_duplicates(subset=["date", "fund_house"])

# Sort records
df = df.sort_values(["date", "fund_house"]).reset_index(drop=True)

# Validate data
assert df["date"].notna().all(), "Invalid dates found"
assert df["fund_house"].notna().all(), "Missing fund house names"
assert df["aum_crore"].notna().all(), "Missing AUM values"
assert (df["aum_crore"] > 0).all(), "Invalid AUM values"
assert (df["num_schemes"] > 0).all(), "Invalid scheme counts"

# Check consistency between AUM units
assert (
    (df["aum_lakh_crore"] * 100000 - df["aum_crore"]).abs() < 0.01
).all(), "AUM unit mismatch found"

# Save cleaned data
df.to_csv(OUTPUT_FILE, index=False, date_format="%Y-%m-%d")

print("AUM cleaning completed!")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Columns:", len(df.columns))
print("Duplicate date-fund pairs:",
      df.duplicated(subset=["date", "fund_house"]).sum())
print("Missing values:", df.isnull().sum().sum())
print("Unique fund houses:", df["fund_house"].nunique())
print("Saved to:", OUTPUT_FILE)
