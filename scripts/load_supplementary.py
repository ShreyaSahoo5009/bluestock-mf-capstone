
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

engine = create_engine(
    f"sqlite:///{DATABASE_FILE.as_posix()}"
)

datasets = {
    "fact_portfolio_holdings":
        "portfolio_holdings_cleaned.csv",

    "fact_benchmark_indices":
        "benchmark_indices_cleaned.csv",

    "monthly_sip_inflows":
        "monthly_sip_inflows_cleaned.csv",

    "category_inflows":
        "category_inflows_cleaned.csv",

    "industry_folio_count":
        "industry_folio_count_cleaned.csv"
}

try:
    with engine.begin() as connection:

        for table_name, filename in datasets.items():

            # Prevent duplicate loading
            exists = connection.execute(
                text("""
                    SELECT COUNT(*)
                    FROM sqlite_master
                    WHERE type='table' AND name=:table_name
                """),
                {"table_name": table_name}
            ).scalar()

            if exists:
                raise ValueError(
                    f"Table {table_name} already exists!"
                )

        for table_name, filename in datasets.items():

            file_path = PROCESSED_DIR / filename

            df = pd.read_csv(file_path)

            df.to_sql(
                table_name,
                con=connection,
                if_exists="fail",
                index=False
            )

            print(f"{table_name}: {len(df)} rows loaded")

    print("\nAll supplementary datasets loaded successfully!")

finally:
    engine.dispose()
