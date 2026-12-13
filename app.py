import streamlit as st
import pickle
import numpy as np

# ---------------- LOAD MODEL ----------------
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaling.pkl', 'rb'))

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Diabetes Prediction System",
    page_icon="🩺",
    layout="centered"
)

# ---------------- TITLE ----------------
st.markdown("<h1 style='text-align: center;'>🩺 Diabetes Prediction System</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Machine Learning Based Health Risk Prediction</p>", unsafe_allow_html=True)
st.write("---")

# ---------------- SIDEBAR ----------------
st.sidebar.header("About Project")
st.sidebar.write("""
This application predicts the likelihood of diabetes using:
- Logistic Regression / Random Forest
- PIMA Indian Diabetes Dataset
- Machine Learning techniques
""")



# ---------------- INPUT FORM ----------------
st.subheader("Enter Patient Details")

col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input("Pregnancies", min_value=0, value=0)
    glucose = st.number_input("Glucose Level (mg/dL)", value=120)
    blood_pressure = st.number_input("Blood Pressure (mmHg)", value=80)
    skin_thickness = st.number_input("Skin Thickness (mm)", value=20)

with col2:
    insulin = st.number_input("Insulin Level (μU/mL)", value=80)
    bmi = st.number_input("BMI (kg/m²)", value=25.0, format="%.1f")
    dpf = st.number_input("Diabetes Pedigree Function", value=0.5, format="%.2f")
    age = st.number_input("Age (years)", min_value=1, value=30)

# ---------------- PREDICTION ----------------
st.write("")
if st.button("🔍 Predict Diabetes"):
    input_data = np.array([[pregnancies, glucose, blood_pressure,
                             skin_thickness, insulin, bmi, dpf, age]])

    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)

    st.write("---")
    st.subheader("Prediction Result")

    if prediction[0] == 1:
        st.error("⚠ **High Risk of Diabetes Detected**")
        st.write("Please consult a healthcare professional.")
    else:
        st.success("✅ **Low Risk of Diabetes**")
        st.write("Maintain a healthy lifestyle.")

# ---------------- FOOTER ----------------
st.write("---")
st.caption("© Diabetes Prediction System | ML Project | Haldia Institute of Technology")
