
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

engine = create_engine(
    f"sqlite:///{DATABASE_FILE.as_posix()}"
)

# Read cleaned AUM data
df = pd.read_csv(
    PROCESSED_DIR / "aum_by_fund_house_cleaned.csv"
)

# Convert date into date_key
df["date"] = pd.to_datetime(df["date"])
df["date_key"] = df["date"].dt.strftime("%Y%m%d").astype(int)

# Select the columns required by fact_aum
aum_df = df[
    [
        "fund_house",
        "date_key",
        "aum_lakh_crore",
        "aum_crore",
        "num_schemes"
    ]
]

with engine.begin() as connection:

    existing = connection.execute(
        text("SELECT COUNT(*) FROM fact_aum")
    ).scalar()

    if existing > 0:
        raise ValueError("fact_aum already contains data!")

    aum_df.to_sql(
        "fact_aum",
        con=connection,
        if_exists="append",
        index=False
    )

    loaded = connection.execute(
        text("SELECT COUNT(*) FROM fact_aum")
    ).scalar()

    print("AUM data loaded successfully!")
    print("Source rows:", len(df))
    print("Rows loaded:", loaded)
    print("Unique fund houses:", aum_df["fund_house"].nunique())

engine.dispose()
