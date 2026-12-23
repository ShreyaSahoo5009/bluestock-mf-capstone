
import pandas as pd
from pathlib import Path

# Define project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Locate original NAV history file
nav_file = list(RAW_DATA_DIR.glob("*02_nav_history.csv"))[0]

# Load original dataset
df = pd.read_csv(nav_file)

print("Original shape:", df.shape)

# Convert date and NAV columns
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# Check invalid dates and NAV values
if df["date"].isna().any():
    raise ValueError("Invalid dates found!")

# Sort by fund code and date
df = df.sort_values(
    ["amfi_code", "date"]
).reset_index(drop=True)

# Remove duplicate fund-date records
df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# Forward-fill existing missing NAV values within each fund
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Validate NAV values
if df["nav"].isna().any():
    raise ValueError("Missing NAV values remain!")

if (df["nav"] <= 0).any():
    raise ValueError("Zero or negative NAV values found!")

# Save cleaned dataset
output_file = PROCESSED_DATA_DIR / "nav_history_cleaned.csv"
df.to_csv(output_file, index=False)

# Final verification
print("\nCleaning completed!")
print("Final shape:", df.shape)
print("Missing values:\n", df.isnull().sum())
print("Duplicate fund-date pairs:",
      df.duplicated(["amfi_code", "date"]).sum())
print("NAV <= 0:", (df["nav"] <= 0).sum())
print("Sorted correctly:",
      df.equals(df.sort_values(
          ["amfi_code", "date"]
      ).reset_index(drop=True)))
print("Saved to:", output_file)
