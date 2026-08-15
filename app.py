import streamlit as st
import pandas as pd
import joblib

model = joblib.load("Logistic_heart.pkl")
scaler = joblib.load("scaler.pkl")
columns = joblib.load("columns.pkl")

st.set_page_config(
    page_title="Heart Disease Predictor",
    page_icon="❤️",
    layout="centered"
)

st.markdown("""
<style>

    .stApp {
        background: linear-gradient(to right, #eef2f7, #ffffff);
    }

    .title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        color: #e63946;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #6c757d;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #ff416c, #ff4b2b);
        color: white;
        border: none;
        border-radius: 12px;
        height: 3.2em;
        font-size: 18px;
        font-weight: 600;
        transition: 0.3s ease;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #ff416c, #ff4b2b);
        color: white !important;
        border: none;
        border-radius: 12px;
        height: 3.2em;
        font-size: 18px;
        font-weight: 700;
        cursor: pointer;
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        background: linear-gradient(90deg, #ff4b2b, #ff416c);
        transform: scale(1.02);
        color: white !important;
    }

    .stButton button p {
        color: white !important;
        font-weight: 700;
        font-size: 18px;
    }

    label {
        font-weight: 600 !important;
        color: #343a40 !important;
    }

    .footer {
        text-align: center;
        color: gray;
        margin-top: 30px;
        font-size: 14px;
    }

</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">❤️ Heart Disease Predictor</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">AI-powered heart disease risk assessment</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 1, 120, 25)
    sex = st.selectbox("Sex", ["M", "F"])
    chest_pain = st.selectbox(
        "Chest Pain Type",
        ["ATA", "NAP", "ASY", "TA"]
    )
    resting_bp = st.number_input("Resting Blood Pressure", 50, 250, 120)
    cholesterol = st.number_input("Cholesterol", 50, 700, 200)

with col2:
    fasting_bs = st.selectbox(
        "Fasting Blood Sugar > 120 mg/dl",
        [0, 1]
    )

    resting_ecg = st.selectbox(
        "Resting ECG",
        ["Normal", "ST", "LVH"]
    )

    max_hr = st.number_input("Maximum Heart Rate", 50, 250, 150)

    exercise_angina = st.selectbox(
        "Exercise Induced Angina",
        ["Y", "N"]
    )

    oldpeak = st.number_input("Oldpeak", 0.0, 10.0, 1.0)

    st_slope = st.selectbox(
        "ST Slope",
        ["Up", "Flat", "Down"]
    )

input_data = {
    'Age': age,
    'RestingBP': resting_bp,
    'Cholesterol': cholesterol,
    'FastingBS': fasting_bs,
    'MaxHR': max_hr,
    'Oldpeak': oldpeak,

    'Sex_M': 1 if sex == 'M' else 0,

    'ChestPainType_ATA': 1 if chest_pain == 'ATA' else 0,
    'ChestPainType_NAP': 1 if chest_pain == 'NAP' else 0,
    'ChestPainType_TA': 1 if chest_pain == 'TA' else 0,

    'RestingECG_Normal': 1 if resting_ecg == 'Normal' else 0,
    'RestingECG_ST': 1 if resting_ecg == 'ST' else 0,

    'ExerciseAngina_Y': 1 if exercise_angina == 'Y' else 0,

    'ST_Slope_Flat': 1 if st_slope == 'Flat' else 0,
    'ST_Slope_Up': 1 if st_slope == 'Up' else 0
}

input_df = pd.DataFrame([input_data])

for col in columns:
    if col not in input_df.columns:
        input_df[col] = 0

input_df = input_df[columns]

numerical_cols = [
    'Age',
    'RestingBP',
    'Cholesterol',
    'MaxHR',
    'Oldpeak'
]

input_df[numerical_cols] = scaler.transform(input_df[numerical_cols])

if st.button("🔍 Predict Now"):

    prediction = model.predict(input_df)[0]

    st.markdown("<br>", unsafe_allow_html=True)

    if prediction == 1:

        st.markdown("""
        <div style="
            background-color:#ffe5e5;
            padding:20px;
            border-radius:15px;
            border-left:8px solid #ff4b4b;
            color:#7a0000;
            font-size:18px;
            font-weight:600;
        ">
            ⚠️ High Risk Detected <br><br>
            The model predicts a higher possibility of heart disease.
            Please consult a healthcare professional.
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div style="
            background-color:#e6fff0;
            padding:20px;
            border-radius:15px;
            border-left:8px solid #00c853;
            color:#004d1a;
            font-size:18px;
            font-weight:600;
        ">
            ✅ Low Risk Detected <br><br>
            The model predicts a lower possibility of heart disease.
            Maintain a healthy lifestyle ❤️
        </div>
        """, unsafe_allow_html=True)