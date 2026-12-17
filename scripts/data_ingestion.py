from pathlib import Path
import pandas as pd
import logging
import re
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)
# Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent
# Define the data folders
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
# Check that the raw data folder exists
if not RAW_DATA_DIR.exists():
    raise FileNotFoundError("Raw data folder not found!")

# Create the processed folder if it doesn't exist
PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

logger.info("Data folders are ready.")
# Find all CSV files in the raw data folder
csv_files = list(RAW_DATA_DIR.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found in the raw data folder!")

logger.info("Found %d CSV files.", len(csv_files))


# Read each CSV file
datasets = {}

for file_path in csv_files:
    try:
        df = pd.read_csv(file_path)

        dataset_name = re.sub(r"^\d+-[0-9a-f]+-", "", file_path.stem)
        datasets[dataset_name] = df

        logger.info(
            "Loaded %s: %d rows and %d columns",
            file_path.name,
            df.shape[0],
            df.shape[1]
        )

    except Exception as e:
        logger.error("Failed to load %s: %s", file_path.name, e)
        raise


# Display column names for every dataset
for name, df in datasets.items():
    logger.info("Columns in %s: %s", name, list(df.columns))

# Check missing values in each dataset
for name, df in datasets.items():
    missing = df.isnull().sum()
    total_missing = missing.sum()

    logger.info(
        "Missing values in %s: %d",
        name,
        total_missing
    )

    if total_missing > 0:
        logger.info("Missing columns: %s", missing[missing > 0].to_dict())

# Check duplicate records in each dataset
for name, df in datasets.items():
    duplicates = df.duplicated().sum()

    logger.info(
        "Duplicate rows in %s: %d",
        name,
        duplicates
    )
# Display data types of all columns
for name, df in datasets.items():
    logger.info("Data types in %s:\n%s", name, df.dtypes)

# Display first five rows of each dataset
for name, df in datasets.items():
    logger.info("First five rows of %s:\n%s", name, df.head())

# Explore Fund Master
fund_master = datasets["01_fund_master"]

# Unique fund houses
logger.info("Unique Fund Houses:\n%s", fund_master["fund_house"].unique())

# Unique fund categories
logger.info("Unique Categories:\n%s", fund_master["category"].unique())

# Unique sub-categories
logger.info("Unique Sub-categories:\n%s", fund_master["sub_category"].unique())

# Unique risk categories
logger.info("Unique Risk Categories:\n%s",
            fund_master["risk_category"].unique())

# Validate AMFI scheme codes

fund_codes = set(fund_master["amfi_code"])

nav_history = datasets["02_nav_history"]
nav_codes = set(nav_history["amfi_code"])

missing_in_nav = fund_codes - nav_codes
extra_in_nav = nav_codes - fund_codes

logger.info("Fund codes missing in NAV history: %s", sorted(missing_in_nav))
logger.info("Extra codes in NAV history: %s", sorted(extra_in_nav))

logger.info("Total unique fund codes: %d", len(fund_codes))
logger.info("Total unique NAV codes: %d", len(nav_codes))
