"""
Trains a Random Forest churn classifier on customer_churn_dataset.csv
and saves the model + scaler + encoded column list to disk for the
Streamlit app (app.py) to load.

Run this once locally before deploying:
    python train_model.py
"""

import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

# ---- Load data ----
df = pd.read_csv('customer_churn_dataset.csv')

# ---- Clean ----
if 'CustomerID' in df.columns:
    df = df.drop(columns=['CustomerID'])
df = df.drop_duplicates()

numerical_cols = ['Age', 'Tenure', 'Usage Frequency', 'Support Calls',
                   'Payment Delay', 'Total Spend', 'Last Interaction']
numerical_cols = [c for c in numerical_cols if c in df.columns]
for col in numerical_cols:
    df[col] = df[col].fillna(df[col].median())

categorical_cols = ['Gender', 'Subscription Type', 'Contract Length']
categorical_cols = [c for c in categorical_cols if c in df.columns]
for col in categorical_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

df = df.dropna(subset=['Churn'])
df['Churn'] = df['Churn'].astype(int)

# ---- Encode ----
df_encoded = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

X = df_encoded.drop(columns=['Churn'])
y = df_encoded['Churn']

# Save the exact column order/names the app must reproduce for new input rows
feature_columns = X.columns.tolist()

# ---- Split & scale ----
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ---- Train ----
model = RandomForestClassifier(random_state=42, n_estimators=200, max_depth=12)
model.fit(X_train_scaled, y_train)

# ---- Evaluate ----
y_pred = model.predict(X_test_scaled)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("F1-Score:", f1_score(y_test, y_pred))

# ---- Save artifacts for the Streamlit app ----
with open('churn_model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)

with open('feature_columns.pkl', 'wb') as f:
    pickle.dump(feature_columns, f)

# Save the unique category values so the app can build dropdowns that match training data
category_values = {col: sorted(df[col].unique().tolist()) for col in categorical_cols}
with open('category_values.pkl', 'wb') as f:
    pickle.dump(category_values, f)

print("\nSaved: churn_model.pkl, scaler.pkl, feature_columns.pkl, category_values.pkl")
print("Feature columns used by the model:", feature_columns)
