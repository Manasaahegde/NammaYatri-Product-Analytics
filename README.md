# Namma Yatri vs Rapido – Customer Feedback Analysis

**Product Analytics | Python | MySQL | SQL | NLP | Power BI**

An end-to-end customer feedback analytics project comparing Namma Yatri and Rapido using Google Play reviews to identify customer pain points, analyze product experiences, and generate data-driven product improvement recommendations.

## Project Overview

This project analyzes **2,750 Google Play reviews** collected between October 28 and November 24, 2026.

| Application | Reviews | Collection Period |
|---|---:|---|
| Namma Yatri | 250 | Oct 28 – Nov 24, 2026 |
| Rapido | 2,500 | Nov 17 – Nov 24, 2026 |
| **Total** | **2,750** | |

The analysis focuses on customer ratings, recurring complaints, feedback themes, and differences in customer experiences across the two applications.

## Business Objectives

- Compare customer ratings and review patterns.
- Identify recurring customer complaints.
- Analyze pricing, cancellations, driver behavior, and customer support.
- Compare customer feedback themes across applications.
- Identify product improvement opportunities.
- Translate customer feedback into actionable product recommendations.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Data collection and processing |
| Pandas | Data cleaning and manipulation |
| MySQL | Data storage |
| SQL | Business analysis |
| NLP | Customer feedback classification |
| Power BI | Interactive dashboards |
| Git & GitHub | Version control |

## Project Workflow

1. **Data Collection:** Collected public Google Play reviews using Python and the third-party `google-play-scraper` library.
2. **Data Cleaning:** Processed review text, ratings, dates, and other relevant fields using Pandas.
3. **Database Management:** Stored structured review data in MySQL.
4. **SQL Analysis:** Analyzed review volume, rating distributions, and customer feedback.
5. **NLP Classification:** Classified eligible reviews into customer feedback themes using keyword-based classification.
6. **Classifier Validation:** Evaluated classification performance using a manually labelled sample.
7. **Power BI Visualization:** Developed four dashboard pages for product and competitive analysis.

## Dataset Summary

| Metric | Value |
|---|---:|
| Total reviews | 2,750 |
| Eligible reviews for theme classification | 1,335 |
| Reviews with assigned themes | 404 |
| Reviews without assigned themes | 931 |
| Unique review-theme assignments | 464 |
| Distinct feedback themes | 8 |

The theme classifier supports multiple labels per review. Therefore, 464 represents theme assignments, not 464 distinct reviews.

## Customer Feedback Themes

The improved classifier identifies eight themes:

| Theme | Assignments |
|---|---:|
| Positive Experience | 180 |
| Pricing | 83 |
| Cancellations | 72 |
| Customer Support | 58 |
| Driver Behaviour | 33 |
| App Usability | 19 |
| Pickup Reliability | 15 |
| Payments | 4 |
| **Total** | **464** |

## Classification Validation

The improved keyword-based classifier was evaluated against a manually labelled diagnostic sample of 124 reviews.

| Metric | Result |
|---|---:|
| Micro Precision | 80.6% |
| Micro Recall | 47.3% |
| Micro F1 Score | 59.6% |
| Exact Match | 36.29% |

The results indicate stronger precision than recall. Some relevant feedback remains unclassified, so theme frequencies should be interpreted as directional findings rather than exhaustive topic prevalence.

## Low-Rated Customer Feedback Analysis

Low-rated reviews are defined as reviews receiving 1–2 stars.

Positive experience is excluded from complaint-theme analysis.

Complaint-theme assignments in the low-rated sample:

| Application | Complaint-theme Assignments |
|---|---:|
| Namma Yatri | 30 |
| Rapido | 254 |

Top complaint themes by assignment count:

| Namma Yatri | Assignments | Rapido | Assignments |
|---|---:|---|---:|
| Cancellations | 9 | Pricing | 78 |
| Customer Support | 8 | Cancellations | 63 |
| Pricing | 5 | Customer Support | 50 |

Theme shares are calculated using distinct low-rated review IDs within the relevant app and date context. This prevents reviews assigned multiple themes from inflating the denominator.

## Power BI Dashboard

The report contains four dashboard pages:

### 1. Overview
- Total reviews
- Average ratings
- Positive and negative review percentages
- Rating distribution
- App-wise comparison
- Key observations

### 2. Customer Pain-Point Themes
- Low-rated customer feedback
- Complaint-theme distribution
- App-wise theme comparison
- Theme counts and customer feedback examples

### 3. Competitive Comparison
- Side-by-side complaint-theme comparison
- Top complaint themes
- Percentage-point differences
- Competitive insights and limitations

### 4. Prioritized Product Recommendations
- Impact versus effort prioritization
- Recommended product improvements
- Proposed success metrics

## Key Analytical Considerations

- The two applications have unequal review sample sizes.
- Their review collection periods are different.
- The collected reviews are not representative random samples of all users.
- Theme classification does not capture every relevant customer concern.
- Multi-label classification means theme assignments can exceed distinct review counts.
- Reviews cannot establish actual retention, conversion, funnel performance, or causal product impact.

Product recommendations should therefore be treated as hypotheses for further investigation rather than measured business outcomes.

## Privacy and Data Security

- Database credentials are stored in local environment variables.
- `.env` files are excluded from Git tracking.
- Raw review text and reviewer usernames are not published.
- Private validation files are excluded from the public repository.
- Review examples are anonymized before publication.

## Project Structure

```text
NammaYatri-Product-Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
├── sql/
├── reports/
├── dashboard/
├── documentation/
├── .gitignore
├── .env.example
└── README.md
```

## Author

**Manasa Hegde**

MCA Graduate | Product Analytics | Business Analysis | Data Analytics
