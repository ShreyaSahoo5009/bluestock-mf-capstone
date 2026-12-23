import pandas as pd
from pathlib import Path

# Define project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Locate original performance file
performance_file = list(
    RAW_DATA_DIR.glob("*07_scheme_performance.csv")
)[0]

# Load original dataset
df = pd.read_csv(performance_file)

print("Original shape:", df.shape)

# Identify numeric columns
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating"
]

# Convert numeric columns
for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

# Validate numeric values
if df[numeric_columns].isna().any().any():
    raise ValueError("Missing or non-numeric performance values found!")

# Validate expense ratio
if (
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
).any():
    raise ValueError("Expense ratios outside 0.1%-2.5% found!")

# Validate standard deviation and drawdown
if (df["std_dev_ann_pct"] < 0).any():
    raise ValueError("Negative standard deviation found!")

if (df["max_drawdown_pct"] > 0).any():
    raise ValueError("Positive maximum drawdown found!")

# Validate Morningstar ratings
if not df["morningstar_rating"].between(1, 5).all():
    raise ValueError("Invalid Morningstar ratings found!")

# Create anomaly review columns
df["anomaly_flag"] = False
df["anomaly_notes"] = ""

# Flag unusually high risk-adjusted ratios for review
for index, row in df.iterrows():
    notes = []

    if row["sharpe_ratio"] > 3:
        notes.append("High Sharpe ratio: review")

    if row["sortino_ratio"] > 5:
        notes.append("High Sortino ratio: review")

    if notes:
        df.at[index, "anomaly_flag"] = True
        df.at[index, "anomaly_notes"] = "; ".join(notes)

# Sort by scheme code
df = df.sort_values(
    "amfi_code"
).reset_index(drop=True)

# Save cleaned dataset
output_file = (
    PROCESSED_DATA_DIR / "scheme_performance_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final verification
print("\nCleaning completed!")
print("Final shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
print(
    "Expense ratios outside range:",
    (
        (df["expense_ratio_pct"] < 0.1) |
        (df["expense_ratio_pct"] > 2.5)
    ).sum()
)
print("Records flagged for review:", df["anomaly_flag"].sum())

print("\nFlagged records:")
print(
    df.loc[
        df["anomaly_flag"],
        ["scheme_name", "sharpe_ratio", "sortino_ratio", "anomaly_notes"]
    ].to_string(index=False)
)

print("\nSaved to:", output_file)
