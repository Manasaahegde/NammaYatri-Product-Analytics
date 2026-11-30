
USE namma_yatri_analytics;

-- 1. Review volume and average rating by app
SELECT
    app,
    COUNT(*) AS total_reviews,
    ROUND(AVG(rating), 2) AS average_rating
FROM app_reviews
GROUP BY app;


-- 2. Rating distribution by app
SELECT
    app,
    rating,
    COUNT(*) AS review_count,
    ROUND(
        COUNT(*) * 100.0 /
        SUM(COUNT(*)) OVER (PARTITION BY app),
        2
    ) AS percentage
FROM app_reviews
GROUP BY app, rating
ORDER BY app, rating DESC;


-- 3. Negative feedback (1-star and 2-star reviews)
SELECT
    app,
    COUNT(*) AS negative_reviews,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*)
         FROM app_reviews AS a
         WHERE a.app = app_reviews.app),
        2
    ) AS negative_review_percentage
FROM app_reviews
WHERE rating IN (1, 2)
GROUP BY app;


-- 4. Review collection period by app
SELECT
    app,
    MIN(review_date) AS first_review_date,
    MAX(review_date) AS last_review_date,
    COUNT(*) AS total_reviews
FROM app_reviews
GROUP BY app;
