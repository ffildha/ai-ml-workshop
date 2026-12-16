import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title="Customer Churn Predictor", page_icon="📉", layout="centered")

# ---- Load trained model artifacts ----
@st.cache_resource
def load_artifacts():
    with open('churn_model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    with open('feature_columns.pkl', 'rb') as f:
        feature_columns = pickle.load(f)
    with open('category_values.pkl', 'rb') as f:
        category_values = pickle.load(f)
    return model, scaler, feature_columns, category_values

model, scaler, feature_columns, category_values = load_artifacts()

st.title("📉 Customer Churn Predictor")
st.write(
    "This app predicts whether a customer is likely to **churn** based on their profile "
    "and usage behavior, using a Random Forest model trained on the "
    "[Customer Churn Dataset](https://www.kaggle.com/datasets/muhammadshahidazeem/customer-churn-dataset)."
)

st.divider()
st.subheader("Enter Customer Details")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=10, max_value=100, value=35)
    tenure = st.number_input("Tenure (months as customer)", min_value=0, max_value=120, value=12)
    usage_frequency = st.number_input("Usage Frequency (uses per month)", min_value=0, max_value=100, value=15)
    support_calls = st.number_input("Support Calls (in the last period)", min_value=0, max_value=50, value=2)

with col2:
    payment_delay = st.number_input("Payment Delay (days)", min_value=0, max_value=90, value=5)
    total_spend = st.number_input("Total Spend ($)", min_value=0, max_value=10000, value=500)
    last_interaction = st.number_input("Days Since Last Interaction", min_value=0, max_value=365, value=10)

gender = st.selectbox("Gender", category_values.get('Gender', ['Male', 'Female']))
subscription_type = st.selectbox("Subscription Type", category_values.get('Subscription Type', ['Basic', 'Standard', 'Premium']))
contract_length = st.selectbox("Contract Length", category_values.get('Contract Length', ['Monthly', 'Quarterly', 'Annual']))

st.divider()

if st.button("Predict Churn", type="primary"):
    # Build a single-row dataframe matching the training data structure
    input_dict = {
        'Age': age,
        'Tenure': tenure,
        'Usage Frequency': usage_frequency,
        'Support Calls': support_calls,
        'Payment Delay': payment_delay,
        'Total Spend': total_spend,
        'Last Interaction': last_interaction,
        'Gender': gender,
        'Subscription Type': subscription_type,
        'Contract Length': contract_length,
    }
    input_df = pd.DataFrame([input_dict])

    # One-hot encode the same way training data was encoded
    input_encoded = pd.get_dummies(input_df, columns=['Gender', 'Subscription Type', 'Contract Length'])

    # Ensure every column the model expects exists (missing dummy columns = 0), in the right order
    for col in feature_columns:
        if col not in input_encoded.columns:
            input_encoded[col] = 0
    input_encoded = input_encoded[feature_columns]

    # Scale using the same scaler fit during training
    input_scaled = scaler.transform(input_encoded)

    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0][1]

    st.divider()
    if prediction == 1:
        st.error(f"⚠️ This customer is **likely to churn** (probability: {probability:.1%})")
    else:
        st.success(f"✅ This customer is **likely to stay** (churn probability: {probability:.1%})")

    st.progress(float(probability))

st.divider()
st.caption("Model: Random Forest Classifier | Trained on the Customer Churn Dataset (Kaggle)")
