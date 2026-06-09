import streamlit as st
import pandas as pd
import joblib


model = joblib.load("house_model.pkl")


st.title("🏠 House Price Prediction")

st.write("Enter house details below...")

bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10, value=3)

bathrooms = st.number_input("Bathrooms", min_value=1.0, max_value=10.0, value=2.0)

sqft_living = st.number_input("Living Area (sqft)", min_value=500, max_value=10000, value=1500)

sqft_lot = st.number_input("Lot Area", min_value=1000, max_value=50000, value=5000)

floors = st.number_input("Floors", min_value=1, max_value=5, value=2)

waterfront = st.selectbox("Waterfront", [0, 1])

view = st.slider("View Rating", 0, 4, 2)

condition = st.slider("Condition", 1, 5, 3)

grade = st.slider("Grade", 1, 13, 7)

yr_built = st.number_input("Year Built", 1950, 2025, 2015)

if st.button("Predict Price"):
    st.write('Button clicked')

    input_data = pd.DataFrame({
        "bedrooms": [bedrooms],
        "bathrooms": [bathrooms],
        "sqft_living": [sqft_living],
        "sqft_lot": [sqft_lot],
        "floors": [floors],
        "waterfront": [waterfront],
        "view": [view],
        "condition": [condition],
        "grade": [grade],
        "yr_built": [yr_built] 
    })

    st.write(input_data)

    prediction = model.predict(input_data)

    st.write(prediction)

    st.success(f"Predicted House Price: ₹ {prediction[0]:,.2f}")