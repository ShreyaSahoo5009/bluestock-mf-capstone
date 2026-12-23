
import sqlite3
from pathlib import Path

# Define project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_DIR = PROJECT_ROOT / "data" / "db"
SCHEMA_FILE = PROJECT_ROOT / "sql" / "schema.sql"

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

# Database location
DATABASE_FILE = DATABASE_DIR / "bluestock_mf.db"

if DATABASE_FILE.exists():
    DATABASE_FILE.unlink()

# Connect to SQLite database
connection = sqlite3.connect(DATABASE_FILE)

try:
    # Enable foreign key constraints
    connection.execute("PRAGMA foreign_keys = ON")

    # Read SQL schema
    with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
        schema = file.read()

    # Execute schema
    connection.executescript(schema)

    # Confirm tables
    cursor = connection.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
    """)

    tables = cursor.fetchall()

    print("Database created successfully!")
    print("\nTables created:")

    for table in tables:
        print("-", table[0])

finally:
    connection.close()

print("\nDatabase saved at:", DATABASE_FILE)
