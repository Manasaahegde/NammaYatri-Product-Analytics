
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_ROOT / "data" / "processed" / "reviews_analysis_master.csv"

# Load database credentials
load_dotenv(PROJECT_ROOT / ".env")

# Expected database columns
COLUMNS = [
    "app",
    "review_id",
    "rating",
    "review_text",
    "review_date",
    "app_version",
    "language",
    "collected_at",
    "year_month",
    "suitable_for_themes",
]


def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    # Read cleaned analysis dataset
    df = pd.read_csv(DATA_FILE)

    missing_columns = set(COLUMNS) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    df = df[COLUMNS].copy()

    # Convert dates to UTC, then remove timezone for MySQL DATETIME.
    # The stored values will represent UTC.
    for column in ["review_date", "collected_at"]:
        df[column] = (
            pd.to_datetime(df[column], utc=True, errors="coerce")
            .dt.tz_convert(None)
        )

    # Convert theme eligibility to boolean
    df["suitable_for_themes"] = (
        df["suitable_for_themes"].astype(bool)
    )

    # Create a safe SQLAlchemy connection URL
    db_url = URL.create(
        drivername="mysql+pymysql",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME"),
    )

    engine = create_engine(db_url)

    # Test connection and load records
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    print("MySQL connection successful!")
    print(f"Rows ready to load: {len(df)}")

    # Append records to the existing table
    df.to_sql(
        name="app_reviews",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=500,
        method="multi",
    )

    # Verify the loaded record count
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT COUNT(*) FROM app_reviews")
        )
        total_rows = result.scalar()

    print("Data loading completed!")
    print(f"Total rows currently in app_reviews: {total_rows}")

    engine.dispose()


if __name__ == "__main__":
    main()
