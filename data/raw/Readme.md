# Raw Data Storage

This directory represents the raw data layer of the Recomart data pipeline.

Raw data is stored in its original format as received from source systems.
No transformations are applied at this stage.

## Data Sources

1. User Interactions
   - Format: CSV
   - File naming: user_interactions_YYYYMMDD.csv
   - Description: Contains user activity such as views, clicks, and ratings.

2. Products
   - Format: JSON
   - File naming: products_YYYYMMDD.json
   - Description: Contains product catalog metadata.

## Storage Principles

- Raw data is immutable
- Files are stored using ingestion date
- Original schema is preserved
- Raw data acts as the single source of truth

Note:
Full datasets are not committed to GitHub. Sample files are included for demonstration.
