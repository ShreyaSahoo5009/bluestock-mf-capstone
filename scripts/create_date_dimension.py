
import pandas as pd
from pathlib import Path

# Project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Generate all calendar dates
dates = pd.date_range(
    start="2022-01-03",
    end="2026-05-29",
    freq="D"
)

# Create date dimension
df = pd.DataFrame({
    "full_date": dates
})

# Generate date key in YYYYMMDD format
df["date_key"] = (
    df["full_date"].dt.strftime("%Y%m%d").astype(int)
)

# Extract calendar attributes
df["year"] = df["full_date"].dt.year
df["quarter"] = df["full_date"].dt.quarter
df["month"] = df["full_date"].dt.month
df["month_name"] = df["full_date"].dt.month_name()
df["day"] = df["full_date"].dt.day
df["day_of_week"] = df["full_date"].dt.day_name()

# Weekend indicator: Saturday = 1, Sunday = 1
df["is_weekend"] = (
    df["full_date"].dt.dayofweek >= 5
).astype(int)

# Convert date to string for SQLite compatibility
df["full_date"] = df["full_date"].dt.strftime("%Y-%m-%d")

# Arrange columns
df = df[
    [
        "date_key",
        "full_date",
        "year",
        "quarter",
        "month",
        "month_name",
        "day",
        "day_of_week",
        "is_weekend"
    ]
]

# Save output
output_file = PROCESSED_DATA_DIR / "dim_date.csv"
df.to_csv(output_file, index=False)

# Verification
print("Date dimension created!")
print("Total dates:", len(df))
print("\nFirst five rows:")
print(df.head().to_string(index=False))

print("\nLast five rows:")
print(df.tail().to_string(index=False))

print("\nDuplicate date keys:", df["date_key"].duplicated().sum())
print("Weekend dates:", df["is_weekend"].sum())
print("Saved to:", output_file)
