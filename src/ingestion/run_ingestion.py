from ingest_user_interactions import ingest_user_interactions
from ingest_products_api import ingest_products

if __name__ == "__main__":
    ingest_user_interactions()
    ingest_products()