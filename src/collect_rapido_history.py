
import time
import pandas as pd
from pathlib import Path
from google_play_scraper import Sort, reviews

APP_ID = "com.rapido.passenger"
MAX_PAGES = 10
PAGE_SIZE = 250

START_DATE = pd.Timestamp("2026-10-28", tz="UTC")
END_DATE = pd.Timestamp("2026-11-24 23:59:59", tz="UTC")

all_records = []
continuation_token = None

for page in range(MAX_PAGES):
    print(f"Fetching Rapido page {page + 1}...")

    result, continuation_token = reviews(
        APP_ID,
        lang="en",
        country="in",
        sort=Sort.NEWEST,
        count=PAGE_SIZE,
        continuation_token=continuation_token,
    )

    if not result:
        print("No more reviews returned.")
        break

    page_dates = []

    for review in result:
        review_date = pd.to_datetime(
            review.get("at"), utc=True, errors="coerce"
        )

        if pd.isna(review_date):
            continue

        page_dates.append(review_date)

        if START_DATE <= review_date <= END_DATE:
            all_records.append({
                "app": "Rapido",
                "review_id": review.get("reviewId"),
                "rating": review.get("score"),
                "review_text": review.get("content"),
                "review_date": review_date,
                "app_version": review.get("reviewCreatedVersion"),
                "language": "en",
                "collected_at": pd.Timestamp.now(tz="UTC"),
            })

    oldest_date = min(page_dates) if page_dates else None
    print(f"Reviews on page: {len(result)}")
    print(f"Oldest review on page: {oldest_date}")

    if oldest_date is not None and oldest_date <= START_DATE:
        print("Reached the target starting date.")
        break

    if continuation_token is None:
        print("No further pages available.")
        break

    time.sleep(1)

if all_records:
    df = pd.DataFrame(all_records)
    df = df.drop_duplicates(subset=["review_id"])

    output = Path("data/raw/rapido_extended_raw.csv")
    df.to_csv(output, index=False, encoding="utf-8-sig")

    print("\nHistorical collection summary:")
    print("Total unique reviews:", len(df))
    print("Date range:", df["review_date"].min(), "to", df["review_date"].max())
    print("Saved to:", output)
else:
    print("No additional reviews collected in the target date range.")
