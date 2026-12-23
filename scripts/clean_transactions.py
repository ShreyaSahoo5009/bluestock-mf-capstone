import pandas as pd
from pathlib import Path

# Define project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Locate original transactions file
transaction_file = list(
    RAW_DATA_DIR.glob("*08_investor_transactions.csv")
)[0]

# Load original dataset
df = pd.read_csv(transaction_file)

print("Original shape:", df.shape)

# Convert date column
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

# Validate dates
if df["transaction_date"].isna().any():
    raise ValueError("Invalid transaction dates found!")

# Standardise transaction types
df["transaction_type"] = (
    df["transaction_type"].str.strip().str.title()
)

# Validate transaction types
valid_types = ["Sip", "Lumpsum", "Redemption"]

if not df["transaction_type"].isin(valid_types).all():
    raise ValueError("Unexpected transaction types found!")

# Standardise SIP spelling
df["transaction_type"] = df["transaction_type"].replace(
    {"Sip": "SIP"}
)

# Validate amounts
if (df["amount_inr"] <= 0).any():
    raise ValueError("Invalid transaction amounts found!")

# Validate KYC status
valid_kyc = ["Verified", "Pending"]

if not df["kyc_status"].isin(valid_kyc).all():
    raise ValueError("Unexpected KYC statuses found!")

# Sort transactions
df = df.sort_values(
    ["transaction_date", "investor_id"]
).reset_index(drop=True)

# Save cleaned dataset
output_file = (
    PROCESSED_DATA_DIR / "investor_transactions_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final verification
print("\nCleaning completed!")
print("Final shape:", df.shape)
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Transaction types:\n", df["transaction_type"].value_counts())
print("KYC statuses:\n", df["kyc_status"].value_counts())
print("Date data type:", df["transaction_date"].dtype)
print("Saved to:", output_file)
