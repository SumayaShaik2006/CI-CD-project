import streamlit as st
import requests

st.title("Student Pass/Fail Prediction")
st.write("Enter marks for 3 subjects to predict whether the student will pass or fail.")
#Input fields for marks in 3 subjects
marks1 = st.number_input("Marks in Maths", min_value=0, max_value=100)
marks2 = st.number_input("Marks in Science", min_value=0, max_value=100)
marks3 = st.number_input("Marks in English", min_value=0, max_value=100)
features = [marks1, marks2, marks3]

if st.button("Predict"):
    response = requests.post("http://localhost:8000/predict", json={"features": features})
    if response.status_code == 200:
        prediction = response.json().get("Prediction")
        st.write(f"The model predicts: {'Pass' if prediction == 1 else 'Fail'}")
    else:
        st.write("Error occurred while making prediction.")
