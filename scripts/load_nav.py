
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

engine = create_engine(
    f"sqlite:///{DATABASE_FILE.as_posix()}"
)

# Read cleaned NAV data
df = pd.read_csv(
    PROCESSED_DIR / "nav_history_cleaned.csv"
)

# Convert date into date_key (YYYYMMDD)
df["date"] = pd.to_datetime(df["date"])
df["date_key"] = df["date"].dt.strftime("%Y%m%d").astype(int)

# Keep only columns required by fact_nav
nav_df = df[["amfi_code", "date_key", "nav"]]

with engine.begin() as connection:

    existing = connection.execute(
        text("SELECT COUNT(*) FROM fact_nav")
    ).scalar()

    if existing > 0:
        raise ValueError("fact_nav already contains data!")

    nav_df.to_sql(
        "fact_nav",
        con=connection,
        if_exists="append",
        index=False
    )

    loaded = connection.execute(
        text("SELECT COUNT(*) FROM fact_nav")
    ).scalar()

    print("NAV data loaded successfully!")
    print("Source rows:", len(df))
    print("Rows loaded:", loaded)
    print("Date key example:", nav_df["date_key"].iloc[0])

engine.dispose()
