
from datetime import datetime, timezone

import pandas as pd
from google_play_scraper import Sort, reviews

APPS = {
    "Namma Yatri": "in.juspay.nammayatri",
    "Rapido": "com.rapido.passenger",
}

REVIEWS_PER_APP = 250


def collect_app_reviews(app_name, app_id):
    print(f"\nCollecting reviews for {app_name}...")

    result, _ = reviews(
        app_id,
        lang="en",
        country="in",
        sort=Sort.NEWEST,
        count=REVIEWS_PER_APP,
    )

    collected_at = datetime.now(timezone.utc).isoformat()

    records = []

    for review in result:
        records.append({
            "app": app_name,
            "review_id": review.get("reviewId"),
            "rating": review.get("score"),
            "review_text": review.get("content"),
            "review_date": review.get("at"),
            "app_version": review.get("reviewCreatedVersion"),
            "language": "en",
            "collected_at": collected_at,
        })

    print(f"Collected {len(records)} reviews for {app_name}.")
    return records


def main():
    all_reviews = []

    for app_name, app_id in APPS.items():
        try:
            all_reviews.extend(
                collect_app_reviews(app_name, app_id)
            )
        except Exception as error:
            print(f"Could not collect {app_name}: {error}")

    if not all_reviews:
        print("\nNo reviews collected. Check the app IDs and connection.")
        return

    df = pd.DataFrame(all_reviews)

    df = df.drop_duplicates(subset=["app", "review_id"])
    df["review_date"] = pd.to_datetime(
        df["review_date"], errors="coerce", utc=True
    )

    output_path = "data/raw/reviews_raw.csv"
    df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print("\nCollection summary:")
    print(df.groupby("app").size())
    print(f"\nTotal reviews: {len(df)}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
