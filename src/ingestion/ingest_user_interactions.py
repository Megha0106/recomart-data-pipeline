import pandas as pd
import logging
from datetime import datetime
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/ingestion.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

SOURCE_FILE = Path("sample_data/user_interactions.csv")
RAW_DIR = Path("data/raw/user_interactions")

REQUIRED_COLUMNS = {
    "user_id",
    "product_id",
    "event_type",
    "event_timestamp"
}

def ingest_user_interactions():
    try:
        logging.info("Starting user interaction ingestion")

        df = pd.read_csv(SOURCE_FILE)

        if not REQUIRED_COLUMNS.issubset(df.columns):
            raise ValueError("Schema validation failed for user_interactions.csv")

        RAW_DIR.mkdir(parents=True, exist_ok=True)
        output_file = RAW_DIR / f"user_interactions_{datetime.now():%Y%m%d}.csv"

        df.to_csv(output_file, index=False)

        logging.info(f"User interactions ingested successfully: {output_file}")

    except Exception as e:
        logging.error(f"User interaction ingestion failed: {e}")
        raise


if __name__ == "__main__":
    ingest_user_interactions()
