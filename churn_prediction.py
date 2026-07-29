import pandas as pd
import joblib
from datetime import datetime

# ==========================
# 1. LOAD MODEL
# ==========================

rf = joblib.load("churn_model.pkl")

# ==========================
# 2. LOAD NEW CUSTOMER DATA
# ==========================

df = pd.read_csv("customers_latest.csv")

# ==========================
# 3. DATA CLEANING
# ==========================

# Fix TotalCharges = 0

mask = df['TotalCharges'] == 0

df.loc[mask, 'TotalCharges'] = (
    df.loc[mask, 'tenure'] *
    df.loc[mask, 'MonthlyCharges']
)

# ==========================
# 4. PREPARE FEATURES
# ==========================

customer_ids = df['customerID']

X = df.drop(
    ['customerID', 'Churn'],
    axis=1,
    errors='ignore'
)

X = pd.get_dummies(
    X,
    drop_first=True
)

# ==========================
# 5. MATCH TRAINING COLUMNS
# ==========================

training_columns = joblib.load(
    "training_columns.pkl"
)

X = X.reindex(
    columns=training_columns,
    fill_value=0
)

# ==========================
# 6. PREDICT CHURN
# ==========================

churn_prob = rf.predict_proba(X)[:, 1]

# ==========================
# 7. CREATE REPORT
# ==========================

report = pd.DataFrame({
    'CustomerID': customer_ids,
    'Churn_Probability': churn_prob
})

report = report.merge(
    df[['customerID',
        'Contract',
        'tenure',
        'MonthlyCharges']],
    left_on='CustomerID',
    right_on='customerID',
    how='left'
)

# ==========================
# 8. FILTER HIGH RISK
# ==========================

report = report[
    report['Churn_Probability'] >= 0.95
]

# ==========================
# 9. ADD ACTION
# ==========================

report['Risk_Level'] = "Critical"

report['Recommended_Action'] = (
    "Retention Call Required"
)

report = report.sort_values(
    'Churn_Probability',
    ascending=False
)

# ==========================
# 10. SAVE REPORT
# ==========================

today = datetime.today().strftime(
    "%Y_%m_%d"
)

file_name = (
    f"High_Risk_Customers_{today}.xlsx"
)

report.to_excel(
    file_name,
    index=False
)

print(
    f"Report Generated: {file_name}"
)

print(
    f"High Risk Customers: {len(report)}"
)
# After model training

rf.fit(X_train, y_train)


import joblib

joblib.dump(rf, "churn_model.pkl")
joblib.dump(X.columns, "training_columns.pkl")

print("Model Saved Successfully")