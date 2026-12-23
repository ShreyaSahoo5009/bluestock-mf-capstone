
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / \
    "1788499985036-da4a0c4a-06_industry_folio_count.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / \
    "processed" / "industry_folio_count_cleaned.csv"

df = pd.read_csv(INPUT_FILE)

original_rows = len(df)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Identify numeric columns
numeric_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

# Convert numeric columns
for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove duplicate months
df = df.drop_duplicates(subset=["month"])

# Sort chronologically
df = df.sort_values("month").reset_index(drop=True)

# Validate
assert df["month"].notna().all(), "Invalid months found"

for column in numeric_columns:
    assert df[column].notna().all(), f"Missing values in {column}"
    assert (df[column] >= 0).all(), f"Negative values in {column}"

assert df["month"].is_unique, "Duplicate months found"

# Check category-total reconciliation
component_total = df[
    [
        "equity_folios_crore",
        "debt_folios_crore",
        "hybrid_folios_crore",
        "others_folios_crore"
    ]
].sum(axis=1)

df["reconciliation_difference"] = (
    df["total_folios_crore"] - component_total
).round(2)

assert df["reconciliation_difference"].abs().max() <= 0.01, (
    "Unexpected reconciliation difference"
)

# Save cleaned data
df.to_csv(
    OUTPUT_FILE,
    index=False,
    date_format="%Y-%m-%d"
)

print("Industry folio count cleaning completed!")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate months:", df["month"].duplicated().sum())
print(
    "Maximum reconciliation difference:",
    df["reconciliation_difference"].abs().max()
)
print("Saved to:", OUTPUT_FILE)
