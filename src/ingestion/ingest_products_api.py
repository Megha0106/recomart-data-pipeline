import requests
import json
import logging
from datetime import datetime
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

logging.basicConfig(
    filename="logs/ingestion.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

PRODUCT_API_URL = "https://fakestoreapi.com/products"
RAW_DIR = Path("data/raw/products")

def ingest_products():
    try:
        logging.info("Starting product API ingestion")

        response = requests.get(PRODUCT_API_URL, timeout=10)
        response.raise_for_status()

        products = response.json()

        normalized_products = []
        for p in products:
            normalized_products.append({
                "product_id": p["id"],
                "title": p["title"],
                "category": p["category"],
                "price": p["price"],
                "rating": p["rating"]["rate"]
            })

        RAW_DIR.mkdir(parents=True, exist_ok=True)
        output_file = RAW_DIR / f"products_{datetime.now():%Y%m%d}.json"

        with open(output_file, "w") as f:
            json.dump(normalized_products, f, indent=2)

        logging.info(f"Product data ingested successfully: {output_file}")

    except Exception as e:
        logging.error(f"Product ingestion failed: {e}")
        raise


if __name__ == "__main__":
    ingest_products()
