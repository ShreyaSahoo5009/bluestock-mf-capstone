
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / \
    "1788499984721-4b860901-05_category_inflows.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / \
    "processed" / "category_inflows_cleaned.csv"

df = pd.read_csv(INPUT_FILE)

original_rows = len(df)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Convert net inflow to numeric
df["net_inflow_crore"] = pd.to_numeric(
    df["net_inflow_crore"], errors="coerce"
)

# Standardise category whitespace without changing category names
df["category"] = df["category"].str.strip()

# Remove duplicate month-category combinations
df = df.drop_duplicates(subset=["month", "category"])

# Sort records
df = df.sort_values(
    ["month", "category"]
).reset_index(drop=True)

# Validate
assert df["month"].notna().all(), "Invalid months found"
assert df["category"].notna().all(), "Missing categories"
assert df["net_inflow_crore"].notna().all(), "Invalid inflow values"
assert df[["month", "category"]].duplicated().sum() == 0

# Save cleaned dataset
df.to_csv(
    OUTPUT_FILE,
    index=False,
    date_format="%Y-%m-%d"
)

print("Category inflows cleaning completed!")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Unique months:", df["month"].nunique())
print("Unique categories:", df["category"].nunique())
print("Missing values:", df.isnull().sum().sum())
print(
    "Duplicate month-category pairs:",
    df[["month", "category"]].duplicated().sum()
)
print("Saved to:", OUTPUT_FILE)
