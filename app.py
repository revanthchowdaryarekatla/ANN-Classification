
import streamlit as st
import pandas as pd
import tensorflow as tf
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder
import pickle

# Load model
model = tf.keras.models.load_model('model.h5')

# Load encoders and scaler
with open('one_hot_encoder_geography.pkl', 'rb') as f:
    one_hot_encoder = pickle.load(f)

with open('label_encoder_gender.pkl', 'rb') as f:
    label_encoder = pickle.load(f)

with open('scalar.pkl', 'rb') as f:
    scaler = pickle.load(f)

# Streamlit UI
st.title("Customer Churn Prediction")

st.write("Please enter the following details to predict whether the customer will churn or not.")

geography = st.selectbox("Geography", one_hot_encoder.categories_[0])
gender = st.selectbox("Gender", label_encoder.classes_)

age = st.slider("Age", 18, 92)
balance = st.number_input("Balance")
credit_score = st.number_input("Credit Score")
estimated_salary = st.number_input("Estimated Salary")
tenure = st.slider("Tenure", 0, 10)
num_of_products = st.slider("Number of Products", 1, 4)
has_cr_card = st.selectbox("Has Credit Card", [0, 1])
is_active_member = st.selectbox("Is Active Member", [0, 1])

# Create input dataframe
input_data = pd.DataFrame([[
    credit_score,
    label_encoder.transform([gender])[0],
    age,
    tenure,
    balance,
    num_of_products,
    has_cr_card,
    is_active_member,
    estimated_salary,
    geography
]], columns=[
    'CreditScore',
    'Gender',
    'Age',
    'Tenure',
    'Balance',
    'NumOfProducts',
    'HasCrCard',
    'IsActiveMember',
    'EstimatedSalary',
    'Geography'
])

# One hot encoding
geo_encoded = one_hot_encoder.transform(input_data[['Geography']]).toarray()

geo_encoded_df = pd.DataFrame(
    geo_encoded,
    columns=one_hot_encoder.get_feature_names_out(['Geography'])
)

# Remove original Geography column
input_data = input_data.drop('Geography', axis=1)

# Combine encoded columns
input_data = pd.concat([input_data, geo_encoded_df], axis=1)

# Match exact training feature order
input_data = input_data[scaler.feature_names_in_]

# Apply scaling
input_data = scaler.transform(input_data)

# Prediction
pred = model.predict(input_data)

# Display result
st.write(f"Prediction Probability: {pred[0][0]:.4f}")
if pred[0][0] > 0.5:
    st.write("The customer is likely to churn.")
else:
    st.write("The customer is not likely to churn.")
