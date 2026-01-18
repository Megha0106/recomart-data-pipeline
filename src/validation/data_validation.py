import pandas as pd
import json
import os
from datetime import datetime

# -------------------------------------------------
# Get project root directory dynamically
# -------------------------------------------------


BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
VALIDATED_DIR = os.path.join(BASE_DIR, "data", "validated")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(VALIDATED_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)


log_file = os.path.join(REPORTS_DIR, "validation_logs.txt")

def log(message):
    with open(log_file, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")

log("Validation started")

validation_summary = {}

# =====================================================
# USER INTERACTIONS VALIDATION
# =====================================================

try:
    interactions_path = os.path.join(
        RAW_DIR,
        "user_interactions",
        "user_interactions_20260115.csv"
    )

    df = pd.read_csv(interactions_path)

    validation_summary["missing_user_id"] = df["user_id"].isnull().sum()
    validation_summary["missing_product_id"] = df["product_id"].isnull().sum()
    validation_summary["missing_event_type"] = df["event_type"].isnull().sum()
    validation_summary["missing_event_timestamp"] = df["event_timestamp"].isnull().sum()

    allowed_events = ["view", "click", "add_to_cart", "purchase"]

    validation_summary["invalid_event_type"] = (
        ~df["event_type"].isin(allowed_events)
    ).sum()

    validation_summary["duplicate_interactions"] = df.duplicated().sum()

    df_valid = df[
        df["user_id"].notnull()
        & df["product_id"].notnull()
        & df["event_type"].isin(allowed_events)
        & df["event_timestamp"].notnull()
    ].drop_duplicates()

    df_valid.to_csv(
        os.path.join(VALIDATED_DIR, "user_interactions_validated.csv"),
        index=False
    )

    log("User interactions validation completed successfully")

except Exception as e:
    log(f"User interactions validation failed: {str(e)}")


# =====================================================
# PRODUCTS VALIDATION
# =====================================================

try:
    products_path = os.path.join(
        RAW_DIR,
        "products",
        "products_20260115.json"
    )

    with open(products_path, "r") as f:
        products = json.load(f)

    df_products = pd.DataFrame(products)

    validation_summary["missing_product_id_products"] = df_products["product_id"].isnull().sum()
    validation_summary["missing_title"] = df_products["title"].isnull().sum()
    validation_summary["missing_category"] = df_products["category"].isnull().sum()
    validation_summary["invalid_price"] = (df_products["price"] < 0).sum()
    validation_summary["invalid_rating"] = (
        ~df_products["rating"].between(0, 5)
    ).sum()

    validation_summary["duplicate_products"] = (
        df_products.duplicated(subset=["product_id"]).sum()
    )

    df_products_valid = df_products[
        df_products["product_id"].notnull()
        & df_products["title"].notnull()
        & df_products["category"].notnull()
        & df_products["price"] >= 0
        & df_products["rating"].between(0, 5)
    ].drop_duplicates(subset=["product_id"])

    with open(
        os.path.join(VALIDATED_DIR, "products_validated.json"),
        "w"
    ) as f:
        json.dump(
            df_products_valid.to_dict(orient="records"),
            f,
            indent=2
        )

    log("Products validation completed successfully")

except Exception as e:
    log(f"Products validation failed: {str(e)}")


# =====================================================
# DATA QUALITY REPORT
# =====================================================

try:
    report_df = pd.DataFrame(
        validation_summary.items(),
        columns=["check", "count"]
    )

    report_df.to_csv(
        os.path.join(REPORTS_DIR, "data_quality_report.csv"),
        index=False
    )

    log("Data quality report generated successfully")

except Exception as e:
    log(f"Report generation failed: {str(e)}")

log("Validation process completed")
