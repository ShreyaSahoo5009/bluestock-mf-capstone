
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

# Connect to SQLite
engine = create_engine(
    f"sqlite:///{DATABASE_FILE.as_posix()}"
)

# Load cleaned CSV files
fund_df = pd.read_csv(
    PROCESSED_DIR / "fund_master_cleaned.csv"
)

date_df = pd.read_csv(
    PROCESSED_DIR / "dim_date.csv"
)

# Insert data into dimension tables
with engine.begin() as connection:

    # Prevent accidental duplicate loading
    fund_count = connection.execute(
        text("SELECT COUNT(*) FROM dim_fund")
    ).scalar()

    date_count = connection.execute(
        text("SELECT COUNT(*) FROM dim_date")
    ).scalar()

    if fund_count > 0 or date_count > 0:
        raise ValueError(
            "Dimension tables already contain data!"
        )

    fund_df.to_sql(
        "dim_fund",
        con=connection,
        if_exists="append",
        index=False
    )

    date_df.to_sql(
        "dim_date",
        con=connection,
        if_exists="append",
        index=False
    )

    # Verify inserted records
    funds_loaded = connection.execute(
        text("SELECT COUNT(*) FROM dim_fund")
    ).scalar()

    dates_loaded = connection.execute(
        text("SELECT COUNT(*) FROM dim_date")
    ).scalar()

    print("Dimension tables loaded successfully!")
    print("Funds loaded:", funds_loaded)
    print("Dates loaded:", dates_loaded)

engine.dispose()
