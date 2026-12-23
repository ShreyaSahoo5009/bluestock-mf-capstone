
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

engine = create_engine(
    f"sqlite:///{DATABASE_FILE.as_posix()}"
)

# Read cleaned transactions
df = pd.read_csv(
    PROCESSED_DIR / "investor_transactions_cleaned.csv"
)

# Convert transaction date to date_key
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"]
)

df["date_key"] = (
    df["transaction_date"].dt.strftime("%Y%m%d").astype(int)
)

# Replace transaction_date with date_key
transaction_df = df.drop(
    columns=["transaction_date"]
)

# Reorder columns to match fact_transactions
transaction_df = transaction_df[
    [
        "investor_id",
        "date_key",
        "amfi_code",
        "transaction_type",
        "amount_inr",
        "state",
        "city",
        "city_tier",
        "age_group",
        "gender",
        "annual_income_lakh",
        "payment_mode",
        "kyc_status"
    ]
]

with engine.begin() as connection:

    existing = connection.execute(
        text("SELECT COUNT(*) FROM fact_transactions")
    ).scalar()

    if existing > 0:
        raise ValueError(
            "fact_transactions already contains data!"
        )

    transaction_df.to_sql(
        "fact_transactions",
        con=connection,
        if_exists="append",
        index=False
    )

    loaded = connection.execute(
        text("SELECT COUNT(*) FROM fact_transactions")
    ).scalar()

    print("Transactions loaded successfully!")
    print("Source rows:", len(df))
    print("Rows loaded:", loaded)

engine.dispose()
