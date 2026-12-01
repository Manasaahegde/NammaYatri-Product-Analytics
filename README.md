# 🚖 Namma Yatri vs Rapido

## Customer Feedback & Product Experience Analysis

**Turning 2,750 Google Play reviews into prioritised product recommendations**

<p align="center">
  <img src="https://img.shields.io/badge/Python-Analysis-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/MySQL-Database-orange?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL">
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-yellow?style=for-the-badge&logo=powerbi&logoColor=black" alt="Power BI">
  <img src="https://img.shields.io/badge/NLP-Text%20Classification-purple?style=for-the-badge" alt="NLP">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Reviews-2%2C750-2563eb?style=flat-square" alt="Reviews">
  <img src="https://img.shields.io/badge/Apps-2-f97316?style=flat-square" alt="Apps">
  <img src="https://img.shields.io/badge/Feedback%20Themes-8-7c3aed?style=flat-square" alt="Feedback Themes">
  <img src="https://img.shields.io/badge/Dashboard%20Pages-4-16a34a?style=flat-square" alt="Dashboard Pages">
</p>

---

## 📌 Project Overview

This project analyses customer feedback for two Indian mobility platforms, **Namma Yatri** and **Rapido**, using Google Play Store reviews.

The objective is to understand customer experiences, identify recurring pain points, compare feedback patterns between the two platforms, and translate customer feedback into actionable product recommendations.

The analysis combines Python-based data collection and preparation, MySQL data validation, SQL analysis, NLP-based theme classification, manual validation, and Power BI visualisation.

Rather than treating ratings as the only measure of customer satisfaction, this project explores what customers are actually saying about pricing, cancellations, customer support, driver behaviour, pickup reliability, payments, and app usability.

### At a glance

| Project Detail | Description |
|---|---|
| Project Type | Product Analytics / Voice of Customer |
| Platforms | Namma Yatri and Rapido |
| Data Source | Google Play Store reviews |
| Total Reviews | 2,750 |
| Namma Yatri Reviews | 250 |
| Rapido Reviews | 2,500 |
| Feedback Themes | 8 |
| Manually Validated Reviews | 124 |
| Database | MySQL |
| Analysis | Python and SQL |
| Visualisation | Power BI |
| Final Output | Four-page interactive dashboard and product recommendations |

---

## 📊 Power BI Dashboard

The project includes four dashboard pages designed to move from an overall understanding of customer feedback to specific product improvement opportunities.

### 1. Overview Dashboard

Provides a high-level view of customer feedback, review volume, average ratings, and the overall experience across both platforms.

![Overview Dashboard](screenshots/01_overview.png)

### 2. Customer Pain-Point Themes

Explores the major feedback themes identified through NLP-based classification, helping highlight recurring customer concerns.

![Customer Pain-Point Themes](screenshots/02_themes.png)

### 3. Competitive Comparison

Compares the distribution of low-star feedback across Namma Yatri and Rapido to identify differences in customer pain points.

![Competitive Comparison](screenshots/03_comparison.png)

### 4. Prioritised Product Recommendations

Converts the analysis into practical product improvement opportunities based on the observed feedback patterns.

![Prioritised Product Recommendations](screenshots/04_recommendations.png)

---

## 🔍 Key Findings

### 1. Overall customer ratings

| Metric | Namma Yatri | Rapido |
|---|---:|---:|
| Reviews Analysed | 250 | 2,500 |
| Average Rating | 4.06 | 3.98 |
| 1–2 Star Reviews | 50 | 568 |
| Low-Star Review Share | 20.0% | 22.7% |

Both platforms have relatively high average ratings. However, low-star reviews provide additional insight into customer dissatisfaction and recurring product issues.

### 2. Collection period

| Platform | Reviews | Collection Date Range |
|---|---:|---|
| Namma Yatri | 250 | 28 Oct 2026 – 24 Nov 2026 |
| Rapido | 2,500 | 17 Nov 2026 – 24 Nov 2026 |

The review samples have different sizes and collection windows. This is an important limitation when interpreting the comparison.

### 3. Customer pain-point comparison

The following analysis focuses on reviews with ratings of **1–2 stars**.

The percentage share is calculated using each platform's own low-star review count:

- Namma Yatri denominator: 50 reviews
- Rapido denominator: 568 reviews

| Theme | Namma Yatri Count | Rapido Count | Namma Yatri Share | Rapido Share | Gap |
|---|---:|---:|---:|---:|---:|
| Customer Support | 8 | 47 | 16.0% | 8.3% | +7.7 pp |
| Cancellations | 8 | 53 | 16.0% | 9.3% | +6.7 pp |
| Pickup Reliability | 3 | 10 | 6.0% | 1.8% | +4.2 pp |
| Driver Behaviour | 3 | 29 | 6.0% | 5.1% | +0.9 pp |
| App Usability | 1 | 15 | 2.0% | 2.6% | -0.6 pp |
| Payments | 0 | 4 | 0.0% | 0.7% | -0.7 pp |
| Pricing | 3 | 54 | 6.0% | 9.5% | -3.5 pp |

**How to interpret the gap:** The gap is calculated as Namma Yatri's percentage minus Rapido's percentage. A positive gap means the theme represents a larger share of Namma Yatri's low-star reviews. A negative gap means it represents a larger share of Rapido's low-star reviews.

### Key observations

- **Customer Support:** Customer support accounts for 16.0% of Namma Yatri's low-star feedback compared with 8.3% for Rapido.
- **Cancellations:** Cancellation-related feedback represents 16.0% of Namma Yatri's low-star reviews and 9.3% of Rapido's.
- **Pickup Reliability:** Namma Yatri has a higher share of pickup reliability complaints in this sample.
- **Pricing:** Pricing represents a larger share of Rapido's low-star feedback, at 9.5% compared with 6.0% for Namma Yatri.
- **Driver Behaviour:** The difference between the platforms is relatively small in this sample.

*Note: Theme assignments can overlap because a review may contain more than one theme. Therefore, theme counts should not be interpreted as unique review counts, and percentages do not necessarily add up to 100%.*

---

## 💡 Product Recommendations

The analysis was translated into product improvement opportunities.

| Priority Area | Observation | Recommended Product Improvement |
|---|---|---|
| Customer Support | Higher relative share of support complaints for Namma Yatri | Improve support accessibility, complaint tracking, and resolution visibility |
| Cancellations | Cancellation feedback is a recurring pain point | Review cancellation workflows, communicate cancellation reasons, and improve cancellation handling |
| Pickup Reliability | Higher relative share of pickup complaints for Namma Yatri | Improve pickup-location clarity, driver-rider coordination, and pickup status updates |
| Pricing Transparency | Pricing complaints form a larger share of Rapido's low-star feedback | Display fare breakdowns clearly and communicate additional charges before booking |
| Driver Behaviour | Driver-related complaints appear in both platforms | Strengthen feedback mechanisms and improve complaint escalation processes |
| App Usability | App usability concerns appear in both platforms | Simplify key booking interactions and improve interface clarity |

These recommendations are based on patterns in customer reviews. They represent potential product improvements, not verified causes of customer dissatisfaction.

---

## 🛠️ Methodology

The project followed a structured analytics workflow:

```text
Google Play Store Reviews
          |
          v
Python Data Collection
          |
          v
Data Cleaning & Preparation
          |
          v
MySQL Data Validation
          |
          v
SQL Analysis
          |
          v
NLP-Based Theme Classification
          |
          v
Manual Validation
          |
          v
Power BI Dashboard
          |
          v
Product Recommendations
```

### Step 1: Data Collection

- Collected public customer reviews from Google Play Store.
- Used Python and the `google-play-scraper` library.
- Collected reviews for Namma Yatri and Rapido.
- Combined the collected reviews into a structured dataset.

### Step 2: Data Cleaning and Preparation

Used Python and Pandas to:

- Clean and standardise review text.
- Handle missing values.
- Prepare date and rating fields.
- Organise the dataset for analysis.
- Identify reviews suitable for theme classification.

### Step 3: MySQL Database and SQL Analysis

Loaded the prepared data into MySQL database `namma_yatri_analytics`.

Performed data checks and SQL analysis to examine:

- Total review volume by platform.
- Average ratings.
- Low-star review distribution.
- Review trends and collection dates.
- Customer feedback theme patterns.

### Step 4: NLP-Based Theme Classification

Developed a keyword-based classification approach using Python to identify eight feedback themes.

| Theme | Description |
|---|---|
| `positive_experience` | Positive customer experiences |
| `pricing` | Fare, cost, and pricing-related feedback |
| `cancellations` | Booking and ride cancellation concerns |
| `customer_support` | Support, complaint, and resolution-related feedback |
| `driver_behaviour` | Driver conduct and interaction-related feedback |
| `app_usability` | App interface and usability concerns |
| `pickup_reliability` | Pickup location, delays, and coordination |
| `payments` | Payment and transaction-related feedback |

The classifier uses keyword-based rules and can assign multiple themes to a review.

### Step 5: Manual Validation

A sample of 124 reviews was manually labelled and compared with the classifier output.

This helped assess classification quality and identify areas where keyword-based classification could miss relevant feedback or assign incorrect themes.

### Step 6: Power BI Visualisation

Built a four-page Power BI dashboard to communicate:

- Overall customer feedback.
- Major pain-point themes.
- Competitive differences.
- Product improvement recommendations.

---

## 📈 NLP Classification Results

The improved theme classification dataset contained:

| Metric | Result |
|---|---:|
| Eligible Reviews | 1,335 |
| Reviews Assigned at Least One Theme | 404 |
| Reviews Without Assigned Themes | 931 |
| Total Review-Theme Assignments | 464 |
| Distinct Themes | 8 |

### Theme assignment distribution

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

A review can receive multiple theme assignments, so the number of assignments is higher than the number of reviews with themes.

### Classifier validation metrics

| Metric | Result |
|---|---:|
| Manually Validated Reviews | 124 |
| Precision | 80.6% |
| Recall | 47.3% |
| F1 Score | 59.6% |
| Exact Match Accuracy | 36.29% |

**Interpretation:**

- Precision of 80.6% indicates that most assigned theme labels were correct in the validation sample.
- Recall of 47.3% indicates that the classifier missed a proportion of relevant themes.
- The results suggest that the classifier is more reliable when assigning themes than when attempting to identify every relevant theme.

The validation sample was selected partly through predicted-theme groups and supplemented with Namma Yatri reviews. It is a diagnostic sample, not a representative random sample of all reviews. The classifier was also refined using this validation work, so these figures should not be treated as independent test-set performance.

---

## 📐 Definitions and Calculation Logic

| Metric | Definition |
|---|---|
| Average Rating | Average star rating of collected reviews |
| Low-Star Reviews | Reviews with ratings of 1 or 2 stars |
| Low-Star Share | Low-star reviews divided by total reviews for the platform |
| Theme Count | Number of review-theme assignments for a given theme |
| Theme Share | Theme count divided by the platform's low-star review base |
| Percentage Point Gap | Namma Yatri theme share minus Rapido theme share |
| Precision | Correct predicted labels divided by all predicted labels |
| Recall | Correct predicted labels divided by all actual labels |
| F1 Score | Harmonic mean of precision and recall |

---

## ⚠️ Limitations

A few limitations should be considered when interpreting the results:

1. **Unequal sample sizes:** Namma Yatri has 250 reviews, while Rapido has 2,500.
2. **Different collection windows:** The review collection periods are not identical.
3. **Review bias:** Public app reviews may not represent the experience of every customer.
4. **Keyword-based classification:** The classifier may miss context, sarcasm, spelling variations, and complex language.
5. **Classification recall:** The validation results show that some relevant themes are missed.
6. **Overlapping themes:** A single review can be assigned multiple themes.
7. **No causal conclusions:** Reviews can reveal reported experiences, but cannot establish the underlying cause of an issue.
8. **No behavioural analytics:** This project does not measure actual booking funnels, retention, conversion, cohorts, or A/B test impact.

The findings should therefore be interpreted as directional customer feedback insights rather than definitive measures of overall platform performance.

---

## 🔐 Data Privacy and Ethics

- Used publicly available Google Play Store review data for analysis.
- Reviewer names and personally identifying details are not included in the public project outputs.
- Raw review datasets and private validation files are excluded from the public repository.
- Sensitive review examples are not reproduced in the README.
- Database credentials and environment variables are excluded using `.gitignore`.

---

## 🧰 Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data collection, cleaning, and processing |
| Pandas | Data manipulation |
| google-play-scraper | Google Play review collection |
| MySQL | Data storage and validation |
| SQL | Data analysis and querying |
| NLP / Keyword Classification | Customer feedback theme identification |
| Power BI | Interactive dashboard development |
| Git & GitHub | Version control and project documentation |
| VS Code | Development environment |

---

## 📂 Repository Structure

```text
NammaYatri-Product-Analytics/
│
├── dashboard/
│   ├── NammaYatri_Product_Feedback_Analysis.pbip
│   ├── NammaYatri_Product_Feedback_Analysis.Report/
│   └── NammaYatri_Product_Feedback_Analysis.SemanticModel/
│
├── documentation/
│   └── data_source_registry.md
│
├── reports/
│   └── classifier_validation_report.txt
│
├── screenshots/
│   ├── 01_overview.png
│   ├── 02_themes.png
│   ├── 03_comparison.png
│   └── 04_recommendations.png
│
├── scripts/
│
├── .env.example
├── .gitignore
└── README.md
```

*Note: Raw and processed datasets, private validation files, local environment files, and Power BI temporary files are excluded from the public repository.*

---

## ▶️ Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/Manasaahegde/NammaYatri-Product-Analytics.git
```

### 2. Navigate to the project directory

```bash
cd NammaYatri-Product-Analytics
```

### 3. Create a Python virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install the required packages

Install the packages required by the project scripts, including:

```bash
pip install pandas mysql-connector-python google-play-scraper
```

### 5. Configure MySQL

Create a local `.env` file using `.env.example` as a reference.

Update your local database credentials. Do not commit `.env` or share your password.

### 6. Open the Power BI project

Open:

```text
dashboard/NammaYatri_Product_Feedback_Analysis.pbip
```

The Power BI project uses local data source paths. The source datasets are not included in the public repository, so the data source paths must be configured with the appropriate local files before refreshing the report.

---

## 🎯 Skills Demonstrated

- Product Analytics
- Voice of Customer Analysis
- Customer Feedback Analysis
- Data Collection and Cleaning
- Python and Pandas
- MySQL and SQL
- NLP-Based Text Classification
- Manual Classification Validation
- KPI Analysis
- Competitive Analysis
- Power BI Dashboard Development
- Data Storytelling
- Product Recommendation and Prioritisation
- Git and GitHub

---

## 👩‍💻 Author

**Manasa Hegde**

MCA Graduate | Aspiring Product Analyst

- **GitHub:** [Manasaahegde](https://github.com/Manasaahegde)
- **Project Repository:** [Namma Yatri vs Rapido – Product Feedback Analysis](https://github.com/Manasaahegde/NammaYatri-Product-Analytics)

---

<p align="center">
  <b>Turning customer feedback into meaningful product insights. 🚀</b>
</p>
