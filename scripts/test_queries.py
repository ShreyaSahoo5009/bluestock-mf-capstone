
import sqlite3
import pandas as pd
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATABASE_FILE = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"
QUERY_FILE = PROJECT_ROOT / "sql" / "queries.sql"

# Read SQL file
with open(QUERY_FILE, "r", encoding="utf-8") as file:
    sql_content = file.read()

# Remove SQL comments
sql_content = re.sub(
    r"--.*",
    "",
    sql_content
)

# Separate individual queries
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

connection = sqlite3.connect(DATABASE_FILE)

print("ANALYTICAL SQL QUERY TESTING\n")

for i, query in enumerate(queries, start=1):

    print(f"\n{'=' * 50}")
    print(f"QUERY {i}")
    print("=" * 50)

    try:
        result = pd.read_sql_query(query, connection)

        print("Status: SUCCESS")
        print("Rows returned:", len(result))
        print(result.head(5).to_string(index=False))

    except Exception as error:
        print("Status: FAILED")
        print("Error:", error)

connection.close()
