# Customer Churn Prediction & Retention Alert System

## Project Overview

This project uses Machine Learning to predict customer churn and identify customers who are at high risk of leaving. The goal is to help businesses take proactive retention actions before customers churn.

The system generates churn probability scores for every customer and automatically flags critical-risk customers for stakeholder review.

---

## Business Problem

Customer churn directly impacts revenue and customer acquisition costs. Businesses need a way to identify customers who are likely to leave so that retention teams can take timely action.

### Objectives

* Predict customer churn using Machine Learning.
* Identify high-risk customers.
* Generate retention-focused reports.
* Support data-driven decision making.

---

## Dataset

**Dataset:** Telco Customer Churn Dataset

**Records:** 69,946 customers

**Target Variable:** Churn (YES / NO)

---

## Project Workflow

```text
Customer Data
      ↓
Data Cleaning
      ↓
Exploratory Data Analysis
      ↓
Feature Engineering
      ↓
Random Forest Model
      ↓
Churn Probability Prediction
      ↓
High-Risk Customer Identification
      ↓
Retention Alert Report
      ↓
Power BI Dashboard
```

---

## Machine Learning Model

### Model Used

Random Forest Classifier

### Why Random Forest?

* Handles large datasets effectively.
* Works well with mixed feature types.
* Provides feature importance.
* Strong performance for classification problems.

---

## Model Performance

| Metric    | Score |
| --------- | ----- |
| Accuracy  | 76%   |
| Precision | 70%   |
| Recall    | 85%   |
| F1 Score  | 76%   |

---

## Key Business Insights

### Overall Churn Rate

46.89%

### Contract Type vs Churn

| Contract Type  | Churn Rate |
| -------------- | ---------- |
| Month-to-month | 69.8%      |
| One Year       | 19.9%      |
| Two Year       | 5.0%       |

### Major Finding

Contract type was the strongest churn predictor.

Customers on month-to-month contracts were significantly more likely to churn than customers on long-term contracts.

---

## Churn Alert System

The model assigns a churn probability score to every customer.

Customers with:

```text
Churn Probability ≥ 95%
```

are classified as **Critical Risk Customers**.

### Results

* High-Risk Customers Identified: 1,787
* Automated retention report generated
* Stakeholder-ready customer risk list created

---

## Dashboard Features

* Customer Churn Overview
* Churn Probability Distribution
* High-Risk Customer Tracking
* Contract Analysis
* Revenue Impact Analysis
* Retention Recommendations
* Interactive KPI Monitoring

---

## Tech Stack

* Python
* Pandas
* NumPy
* Scikit-Learn
* Joblib
* Matplotlib
* Seaborn
* Excel
* Power BI

---

## Business Impact

This solution helps organisations:

* Reduce customer churn.
* Improve customer retention.
* Prioritise high-risk customers.
* Enable proactive business decisions through analytics and Machine Learning.

---

## Future Enhancements

* Automated email alerts for high-risk customers.
* Real-time dashboard integration.
* Advanced models such as XGBoost and LightGBM.
* Customer retention recommendation engine.

---

## Author

Data Analytics & Business Analytics Project

Focus Areas:

* Data Analysis
* Machine Learning
* Customer Analytics
* Business Intelligence
* Retention Strategy
