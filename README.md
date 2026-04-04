# Telecom Customer Churn & Subscriber Lifecycle Analysis

## Problem Statement
Telecom companies lose significant revenue due to customer churn. This project analyzes subscriber lifecycle data to identify key churn drivers including tenure, plan type, billing method, and service usage and builds a predictive model to flag at risk customers.

## Tools & Technologies
- **Python** (Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn)
- **SQL** (SQLite for querying and aggregating subscriber data)
- **Tableau** (Interactive churn dashboard)
- **Dataset:** IBM Telco Customer Churn — [Kaggle Link](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)

## 📁 Project Structure
```
telecom-churn-analysis/
│
├── data/
│   └── telco_churn.csv          # Raw dataset
│
├── notebooks/
│   └── churn_analysis.ipynb     # Main analysis notebook
│
├── sql/
│   └── churn_queries.sql        # SQL queries for KPI analysis
│
├── visuals/
│   └── dashboard_screenshot.png # Tableau dashboard preview
│
└── README.md
```

## Key Analysis Areas
- Churn rate by tenure, contract type, and payment method
- ARPU (Average Revenue Per User) segmentation
- Subscriber activation and churn trends over time
- Predictive modeling using Logistic Regression and Random Forest

## Visualizations
![Churn by Contract](visuals/churn_by_contract.png)
![Churn by Tenure](visuals/churn_by_tenure.png)
![Monthly Charges](visuals/monthly_charges_churn.png)
![Feature Importance](visuals/feature_importance.png)

## How to Run
```bash
git clone https://github.com/YOUR_USERNAME/telecom-churn-analysis.git
cd telecom-churn-analysis
pip install -r requirements.txt
jupyter notebook notebooks/churn_analysis.ipynb
```

## Results & Insights
- **Overall Churn Rate:** 26.58%
- **Churned customers** had 2x shorter tenure (18 months vs 38 months) compared to retained customers
- **Churned customers** paid 21% higher monthly charges ($74.44 vs $61.31)
- **Logistic Regression:** 79% accuracy, ROC-AUC: 0.83
- **Random Forest:** 79% accuracy, ROC-AUC: 0.81
- Month-to-month contract customers showed significantly higher churn compared to long-term contracts

## 👤 Author
**Swati Kumari**  
Data & Business Analyst | SQL • Python • Tableau • Power BI  
[LinkedIn](https://linkedin.com/in/YOUR_PROFILE) | [GitHub](https://github.com/YOUR_USERNAME)
