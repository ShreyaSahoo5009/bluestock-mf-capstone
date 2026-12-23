import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / \
    "1788499982615-f9647ab2-10_benchmark_indices.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / \
    "processed" / "benchmark_indices_cleaned.csv"

df = pd.read_csv(INPUT_FILE)
original_rows = len(df)

# Standardise data types
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["index_name"] = df["index_name"].str.strip()
df["close_value"] = pd.to_numeric(df["close_value"], errors="coerce")

# Remove duplicate date-index combinations
df = df.drop_duplicates(
    subset=["date", "index_name"]
)

# Sort records
df = df.sort_values(
    ["index_name", "date"]
).reset_index(drop=True)

# Validate data
assert df["date"].notna().all()
assert df["index_name"].notna().all()
assert df["close_value"].notna().all()
assert (df["close_value"] > 0).all()

assert not df.duplicated(
    subset=["date", "index_name"]
).any()

# Save cleaned dataset
df.to_csv(
    OUTPUT_FILE,
    index=False,
    date_format="%Y-%m-%d"
)

print("Benchmark indices cleaning completed!")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Unique indices:", df["index_name"].nunique())
print("Missing values:", df.isnull().sum().sum())
print(
    "Duplicate date-index pairs:",
    df.duplicated(
        subset=["date", "index_name"]
    ).sum()
)
print("Minimum closing value:", df["close_value"].min())
print("Maximum closing value:", df["close_value"].max())
print("Saved to:", OUTPUT_FILE)
