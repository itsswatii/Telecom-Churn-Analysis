# ============================================================
# Telecom Customer Churn & Subscriber Lifecycle Analysis
# Author: Lakshmi Sahitya Mulumudi
# Tools: Python, Pandas, Scikit-learn, Matplotlib, Seaborn
# Dataset: IBM Telco Customer Churn (Kaggle)
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

# ============================================================
# 1. LOAD DATA
# ============================================================
df = pd.read_csv('data/telco_churn.csv')
print("Shape:", df.shape)
print(df.head())

# ============================================================
# 2. DATA CLEANING & PREPROCESSING
# ============================================================
# Convert TotalCharges to numeric
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Drop missing values
df.dropna(inplace=True)

# Drop CustomerID (not needed for analysis)
df.drop(columns=['customerID'], inplace=True)

# Encode target variable
df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})
df['Churn'] = df['Churn'].astype(str)

print("\nChurn Distribution:")
print(df['Churn'].value_counts(normalize=True) * 100)

# ============================================================
# 3. EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================

# --- Churn Rate by Contract Type ---
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='Contract', hue='Churn', palette='Set2')
plt.title('Churn by Contract Type')
plt.xlabel('Contract Type')
plt.ylabel('Count')
plt.legend(title='Churn', labels=['No', 'Yes'])
plt.tight_layout()
plt.savefig('visuals/churn_by_contract.png')
plt.show()

# --- Churn Rate by Tenure ---
plt.figure(figsize=(10, 5))
sns.histplot(data=df, x='tenure', hue='Churn', bins=30, kde=True, palette='Set1')
plt.title('Churn Distribution by Tenure')
plt.xlabel('Tenure (Months)')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('visuals/churn_by_tenure.png')
plt.show()

# --- Monthly Charges vs Churn ---
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='Churn', y='MonthlyCharges', palette='coolwarm')
plt.title('Monthly Charges by Churn Status')
plt.xticks([0, 1], ['No Churn', 'Churned'])
plt.tight_layout()
plt.savefig('visuals/monthly_charges_churn.png')
plt.show()

# ============================================================
# 4. FEATURE ENGINEERING & ENCODING
# ============================================================
df_model = df.copy()

# Label encode all categorical columns
le = LabelEncoder()
cat_cols = df_model.select_dtypes(include='object').columns
for col in cat_cols:
    df_model[col] = le.fit_transform(df_model[col])

# Define features and target
X = df_model.drop(columns=['Churn'])
y = df_model['Churn']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ============================================================
# 5. MODELING
# ============================================================

# --- Logistic Regression ---
lr = LogisticRegression(max_iter=1000)
lr.fit(X_train, y_train)
y_pred_lr = lr.predict(X_test)

print("\n--- Logistic Regression ---")
print(classification_report(y_test, y_pred_lr))
print("ROC-AUC:", roc_auc_score(y_test, lr.predict_proba(X_test)[:, 1]))

# --- Random Forest ---
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

print("\n--- Random Forest ---")
print(classification_report(y_test, y_pred_rf))
print("ROC-AUC:", roc_auc_score(y_test, rf.predict_proba(X_test)[:, 1]))

# --- Feature Importance ---
feat_importance = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False)

plt.figure(figsize=(10, 6))
feat_importance.head(10).plot(kind='bar', color='steelblue')
plt.title('Top 10 Features Driving Churn')
plt.ylabel('Importance Score')
plt.tight_layout()
plt.savefig('visuals/feature_importance.png')
plt.show()

# ============================================================
# 6. KPI SUMMARY
# ============================================================
print("\n========== KPI SUMMARY ==========")
churn_numeric = df['Churn'].map({'1': 1, '0': 0})
print(f"Overall Churn Rate: {churn_numeric.mean()*100:.2f}%")
print(f"Avg Monthly Charges (Churned): ${df[df['Churn']=='1']['MonthlyCharges'].mean():.2f}")
print(f"Avg Monthly Charges (Retained): ${df[df['Churn']=='0']['MonthlyCharges'].mean():.2f}")
print(f"Avg Tenure (Churned): {df[df['Churn']=='1']['tenure'].mean():.1f} months")
print(f"Avg Tenure (Retained): {df[df['Churn']=='0']['tenure'].mean():.1f} months")
