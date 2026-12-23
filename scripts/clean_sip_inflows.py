
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "raw" / \
    "1788499984405-d702a6c6-04_monthly_sip_inflows.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / \
    "processed" / "monthly_sip_inflows_cleaned.csv"

df = pd.read_csv(INPUT_FILE)

original_rows = len(df)

# Convert month into datetime
df["month"] = pd.to_datetime(df["month"], format="%Y-%m", errors="coerce")

# Convert numeric columns
numeric_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove duplicate months
df = df.drop_duplicates(subset=["month"])

# Sort chronologically
df = df.sort_values("month").reset_index(drop=True)

# Validate
assert df["month"].notna().all(), "Invalid months found"

for column in numeric_columns:
    assert (df[column].dropna() >= 0).all(), f"Negative values in {column}"

assert df["month"].is_unique, "Duplicate months found"

# Flag unusually high new SIP account values
df["anomaly_flag"] = (
    df["new_sip_accounts_lakh"] > 20
).astype(int)

df["anomaly_notes"] = df["anomaly_flag"].map({
    0: "",
    1: "Unusually high new SIP accounts; review source"
})

# Save
df.to_csv(OUTPUT_FILE, index=False, date_format="%Y-%m-%d")

print("SIP inflows cleaning completed!")
print("Original rows:", original_rows)
print("Final rows:", len(df))
print("Missing YoY growth values:", df["yoy_growth_pct"].isna().sum())
print("Flagged records:", df["anomaly_flag"].sum())
print("Duplicate months:", df["month"].duplicated().sum())
print("Missing values:", df.isnull().sum().sum())
print("Saved to:", OUTPUT_FILE)
