# Assignment 6: Customer Churn Prediction - Classification Models

**Participant Name:** FATHIMA FILDHA
**MUID:** fathimafildha@mulearn

## 💼 Business Objective
Customer churn — when customers discontinue a subscription or service — directly impacts revenue, growth, and long-term customer relationships. This project builds a classification model to predict whether a customer is likely to churn, so the business can proactively identify at-risk customers and target them with retention offers before they leave, rather than reacting after the fact.

## 📂 Dataset Overview
**Dataset:** Customer Churn Dataset
**Source:** https://www.kaggle.com/datasets/muhammadshahidazeem/customer-churn-dataset

The dataset contains 64,374 customer records with 12 columns describing each customer's profile and usage behavior, along with whether they churned.

## 🎯 Features & Target Variable
**Target variable:** `Churn` (binary: 1 = churned, 0 = retained)

**Numerical features:** `Age`, `Tenure`, `Usage Frequency`, `Support Calls`, `Payment Delay`, `Total Spend`, `Last Interaction`
**Categorical features:** `Gender`, `Subscription Type`, `Contract Length`
**Dropped:** `CustomerID` (unique identifier, no predictive value)

**Class balance:** 52.6% not churned (33,881 customers) vs 47.4% churned (30,493 customers) — a fairly balanced dataset, so no special class-imbalance handling (like SMOTE) was strictly necessary.

## 🛠 Preprocessing Pipeline
1. **Missing values:** Checked and found none in the raw dataset (0 missing across all 12 columns) — still built median/mode-fill logic into the pipeline for robustness on other data splits.
2. **Duplicates:** Checked and found 0 duplicate rows.
3. **Dropped `CustomerID`:** A unique identifier carries no predictive signal and would only add noise.
4. **Encoding:** `Gender`, `Subscription Type`, and `Contract Length` were one-hot encoded (with `drop_first=True` to avoid multicollinearity), since they're all low-cardinality categorical columns with no natural ordering.
5. **Train/test split:** 80/20 split, stratified on `Churn` to preserve the class ratio in both sets.
6. **Feature scaling:** Standardization (`StandardScaler`) applied to all features — necessary for Logistic Regression's coefficient-based optimization; harmless (and applied for consistency) to the tree-based models, which are scale-invariant.

## 🤖 Models Implemented
1. Logistic Regression
2. Decision Tree Classifier (max_depth=10)
3. Random Forest Classifier (n_estimators=200, max_depth=12)

## 📊 Performance Comparison

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---|---|---|---|
| **Decision Tree Classifier** | **0.9982** | **0.9971** | **0.9992** | **0.9981** |
| Random Forest Classifier | 0.9980 | 0.9989 | 0.9969 | 0.9979 |
| Logistic Regression | 0.8271 | 0.8136 | 0.8237 | 0.8186 |

*(Confusion matrices for all three models are saved as `confusion_matrices.png` and included in the notebook.)*

## 🏆 Best-Performing Model & Justification
**Decision Tree Classifier** is the best performer here, very narrowly ahead of Random Forest, with both dramatically outperforming Logistic Regression.

**Why:** Churn in this dataset appears to follow sharp, non-linear thresholds (e.g. a customer with a certain number of support calls or payment delay days becomes very likely to churn) rather than a smooth linear relationship. Logistic Regression assumes a linear decision boundary, which clearly can't capture this — its accuracy sits ~17 points below the tree-based models. Both tree-based models achieve near-perfect scores (>99.7% across all metrics), with the single Decision Tree edging out Random Forest slightly, likely because the underlying churn rule in this dataset is simple and clean enough that ensembling offers no extra benefit — and may even average away a bit of a very sharp, clean split.

## 🔍 Key Observations
1. Tree-based models overwhelmingly outperform Logistic Regression (99.8% vs 82.7% accuracy) — this points to genuinely non-linear churn thresholds in the data (e.g. sharp jumps in churn likelihood past certain support-call or payment-delay values), not just noise.
2. The dataset is very clean: zero missing values, zero duplicates across 64,374 rows — minimal cleaning was required.
3. The two classes are reasonably balanced (52.6% / 47.4%), so no special imbalance-handling technique was necessary for fair model training.
4. Recall (0.9992 for Decision Tree) is especially high — meaning the model rarely misses an actual churner, which is the most business-critical error to avoid (a missed churner is a lost customer with no intervention).
5. Precision is also very high (0.9971), meaning the model rarely raises a false alarm on loyal customers — important since unnecessary retention outreach has its own cost.

## 💡 Business Recommendations
1. Deploy the Decision Tree (or Random Forest) model to score all active customers on churn risk on a regular cadence (e.g. weekly), and route high-risk customers to a retention team.
2. Focus retention offers on customers with elevated `Support Calls` and `Payment Delay`, since these appear to be the strongest churn signals based on model behavior.
3. Consider differentiated retention strategy by `Contract Length` and `Subscription Type`, since these segments may respond differently to retention offers (e.g. monthly-contract customers may need a different incentive than annual-contract customers).

## 🚀 Future Improvements
1. **Hyperparameter tuning** (GridSearchCV/RandomizedSearchCV) on tree depth, number of estimators, and minimum samples per leaf to see if performance can be pushed even higher or made more stable.
2. **Try gradient boosting models** (XGBoost, LightGBM) as an additional comparison point, since they often match or exceed Random Forest on structured/tabular data.
3. **Feature importance analysis** to explicitly identify and rank which features (e.g. Support Calls vs Payment Delay) drive the model's predictions, giving the business clearer, more actionable retention triggers.
4. **Cross-validation** (k-fold) instead of a single train/test split, to confirm these very high scores are stable and not an artifact of one particular split.

## 📁 Repository Contents
- `customer_churn_prediction.ipynb` — Full preprocessing, model development, evaluation, and comparison workflow
- `confusion_matrices.png` — Confusion matrix visualizations for all three models
- `README.md` — This file

## ⚙️ How to Run
1. Download the dataset CSV from the Kaggle link above (or the Google Drive backup) and save it as `customer_churn_dataset.csv` in the same folder as `customer_churn_prediction.ipynb`
2. Run `pip install pandas numpy matplotlib seaborn scikit-learn` if not already installed
3. Open `customer_churn_prediction.ipynb` in Jupyter and run all cells
