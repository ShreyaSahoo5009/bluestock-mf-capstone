
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

engine = create_engine(
    f"sqlite:///{DATABASE_FILE.as_posix()}"
)

# Read cleaned performance data
df = pd.read_csv(
    PROCESSED_DIR / "scheme_performance_cleaned.csv"
)

# Keep only columns available in fact_performance
performance_df = df.drop(
    columns=["scheme_name", "fund_house", "category", "plan"]
)

with engine.begin() as connection:

    existing = connection.execute(
        text("SELECT COUNT(*) FROM fact_performance")
    ).scalar()

    if existing > 0:
        raise ValueError(
            "fact_performance already contains data!"
        )

    performance_df.to_sql(
        "fact_performance",
        con=connection,
        if_exists="append",
        index=False
    )

    loaded = connection.execute(
        text("SELECT COUNT(*) FROM fact_performance")
    ).scalar()

    print("Performance data loaded successfully!")
    print("Source rows:", len(df))
    print("Rows loaded:", loaded)
    print("Columns loaded:", len(performance_df.columns))

engine.dispose()
