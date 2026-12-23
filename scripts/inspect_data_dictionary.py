import pandas as pd
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

print("CLEANED CSV FILES")

for file in sorted(PROCESSED_DIR.glob("*.csv")):
    df = pd.read_csv(file, nrows=5)
    print(f"\n{file.name}")
    for column, dtype in df.dtypes.items():
        print(f"  {column}: {dtype}")

print("\nDATABASE TABLES")

connection = sqlite3.connect(DATABASE_FILE)
tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name",
    connection
)

for table in tables["name"]:
    print(f"\n{table}")
    columns = pd.read_sql_query(
        f"PRAGMA table_info('{table}')",
        connection
    )
    for _, column in columns.iterrows():
        print(f"  {column['name']}: {column['type']}")

connection.close()
