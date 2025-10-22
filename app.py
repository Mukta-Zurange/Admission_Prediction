import streamlit as st
import joblib

# Load your saved classifier
classifier2 = joblib.load('classifier2.pkl')

# --- Title ---
st.title("🎓 GRE/TOEFL Admission Predictor")
st.write("Enter the student details to predict the chances of admission.")

# --- Input fields with initial values set to 0 ---
GRE_Score = st.number_input("GRE Score (out of 340):", min_value=0, max_value=340, value=0)
TOEFL_Score = st.number_input("TOEFL Score (out of 120):", min_value=0, max_value=120, value=0)
University_Rating = st.number_input("University Rating (0-5):", min_value=0, max_value=5, value=0)
SOP = st.number_input("SOP Score (0-5):", min_value=0.0, max_value=5.0, value=0.0, step=0.1)
LOR = st.number_input("LOR Score (0-5):", min_value=0.0, max_value=5.0, value=0.0, step=0.1)
CGPA = st.number_input("CGPA (out of 10):", min_value=0.0, max_value=10.0, value=0.0, step=0.1)
Research = st.selectbox("Research Experience:", ["No", "Yes"])
Research_val = 1 if Research == "Yes" else 0

# --- Predict button ---
if st.button("Predict Admission"):
    X = [[GRE_Score, TOEFL_Score, University_Rating, SOP, LOR, CGPA, Research_val]]
    prediction = classifier2.predict(X)[0]
    
    if prediction == 1:
        st.success(" Congrats! You are likely to get admission!")
    else:
        st.error(" Better luck next time. Admission seems unlikely.")
