
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"

expected_rows = {
    "dim_fund": 40,
    "dim_date": 1608,
    "fact_nav": 46000,
    "fact_transactions": 32778,
    "fact_performance": 40,
    "fact_aum": 90,
    "fact_portfolio_holdings": 322,
    "fact_benchmark_indices": 8050,
    "monthly_sip_inflows": 48,
    "category_inflows": 144,
    "industry_folio_count": 21
}

conn = sqlite3.connect(DATABASE_FILE)

print("FINAL DATABASE VERIFICATION\n")

total = 0
all_passed = True

for table, expected in expected_rows.items():

    actual = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    status = "PASS" if actual == expected else "FAIL"

    print(
        f"{table}: {actual:,} / {expected:,} - {status}"
    )

    total += actual

    if actual != expected:
        all_passed = False

print("\nTotal records:", f"{total:,}")

violations = conn.execute(
    "PRAGMA foreign_key_check"
).fetchall()

print("Foreign key violations:", violations)

if violations:
    all_passed = False

print(
    "\nFINAL STATUS:",
    "ALL CHECKS PASSED" if all_passed else "CHECKS FAILED"
)

conn.close()
