
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

for folder_name in ["raw", "processed"]:
    folder = PROJECT_ROOT / "data" / folder_name

    print(f"\n{'=' * 60}")
    print(f"{folder_name.upper()} DATASETS")
    print("=" * 60)

    for file_path in sorted(folder.glob("*.csv")):
        df = pd.read_csv(file_path, nrows=5)

        # Read the full file only to count rows
        total_rows = sum(1 for _ in open(file_path, encoding="utf-8")) - 1

        print(f"\nFile: {file_path.name}")
        print(f"Rows: {total_rows}")
        print(f"Columns: {list(df.columns)}")
