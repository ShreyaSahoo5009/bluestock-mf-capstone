
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

connection = sqlite3.connect(DATABASE_FILE)

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

print("DATABASE ROW COUNT VERIFICATION\n")

total = 0

for table in tables:
    query = f"SELECT COUNT(*) FROM {table}"
    count = connection.execute(query).fetchone()[0]

    print(f"{table}: {count:,} rows")
    total += count

print(f"\nTotal records: {total:,}")

violations = connection.execute(
    "PRAGMA foreign_key_check"
).fetchall()

print("\nForeign key violations:", violations)

print("\nfact_aum columns:")
for column in connection.execute(
    "PRAGMA table_info(fact_aum)"
):
    print(column[1], "-", column[2])

connection.close()
