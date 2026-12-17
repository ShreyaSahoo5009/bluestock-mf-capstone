
import time
import requests
import pandas as pd
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Mutual fund scheme codes
schemes = {
    "HDFC_Top_100": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

logger.info("Live NAV fetching script initialized.")

# Fetch NAV data for each scheme
for scheme_name, scheme_code in schemes.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        logger.info("Fetching NAV for %s...", scheme_name)

        # Retry failed requests up to 3 times
        for attempt in range(1, 4):
            try:
                response = requests.get(url, timeout=30)
                response.raise_for_status()
                break

            except requests.exceptions.RequestException:
                if attempt == 3:
                    raise

                logger.warning(
                    "Attempt %d failed for %s. Retrying...",
                    attempt,
                    scheme_name
                )

                time.sleep(2 * attempt)

        # Convert API response into JSON
        data = response.json()

        # Extract NAV records
        nav_records = data["data"]

        # Convert records into a Pandas DataFrame
        df = pd.DataFrame(nav_records)

        # Add AMFI scheme code
        df["amfi_code"] = int(scheme_code)

        # Save as CSV
        output_file = RAW_DATA_DIR / f"{scheme_name}_live_nav.csv"
        df.to_csv(output_file, index=False)

        logger.info(
            "Successfully saved %s: %d NAV records",
            scheme_name,
            len(df)
        )

    except requests.exceptions.RequestException as e:
        logger.error("API request failed for %s: %s", scheme_name, e)

    except (KeyError, ValueError, TypeError) as e:
        logger.error("Invalid API response for %s: %s", scheme_name, e)


# Verify downloaded NAV files
logger.info("Verifying downloaded NAV files...")

for scheme_name in schemes:
    file_path = RAW_DATA_DIR / f"{scheme_name}_live_nav.csv"

    if file_path.exists():
        df = pd.read_csv(file_path)

        logger.info(
            "%s: File exists | Shape: %s | Columns: %s",
            scheme_name,
            df.shape,
            list(df.columns)
        )
    else:
        logger.error("%s: File not found!", scheme_name)
