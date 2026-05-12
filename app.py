import streamlit as st
import pandas as pd
import joblib

# 1. Page Configuration
st.set_page_config(
    page_title="HeartCare AI | Diagnostic Portal",
    page_icon="💖",
    layout="wide"
)

# 2. Custom Professional Styling (CSS)
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }

    /* Card-like containers for inputs */
    [data-testid="stVerticalBlock"] > div:has(div.stNumberInput) {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        margin-bottom: 10px;
    }

    /* Header Styling */
    .main-header {
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        color: #1E3A8A;
        text-align: center;
        font-weight: 800;
        padding-top: 20px;
    }

    /* Button Styling */
    div.stButton > button:first-child {
        background: linear-gradient(to right, #2563EB, #3B82F6);
        color: white;
        border: none;
        padding: 15px 30px;
        border-radius: 10px;
        font-weight: bold;
        font-size: 20px;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 4px 15px rgba(37, 99, 235, 0.3);
    }

    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(37, 99, 235, 0.4);
    }
    
    /* Input Labels */
    .stMarkdown p {
        font-weight: 600;
        color: #4B5563;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Load Assets
@st.cache_resource
def load_assets():
    model = joblib.load("KNN_heart.pkl")
    scaler = joblib.load("scaler.pkl")
    expected_columns = joblib.load("columns.pkl")
    return model, scaler, expected_columns

model, scaler, expected_columns = load_assets()

# 4. Header Section
st.markdown("<h1 class='main-header'>💖 HEARTCARE AI DASHBOARD</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #6B7280;'>Advanced Machine Learning for Early Cardiac Detection</p>", unsafe_allow_html=True)
st.write("---")

# 5. Organized Input Layout
with st.container():
    col1, col2, col3 = st.columns([1, 1, 1], gap="medium")

    with col1:
        st.markdown("### 👤 Patient Info")
        age = st.number_input("Age", 1, 100, 40)
        sex = st.selectbox("Biological Sex", ["M", "F"])
        resting_bp = st.slider("Resting Blood Pressure", 80, 200, 120)

    with col2:
        st.markdown("### 🧪 Lab Results")
        cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
        fasting_bs = st.radio("Fasting Blood Sugar > 120", [0, 1], horizontal=True, help="0: No, 1: Yes")
        max_hr = st.slider("Max Heart Rate", 60, 220, 150)

    with col3:
        st.markdown("### 🩺 Clinical Data")
        chest_pain = st.selectbox("Chest Pain Type", ["ASY", "ATA", "NAP", "TA"])
        st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])
        exercise_angina = st.radio("Exercise Angina", ["Y", "N"], horizontal=True)

    with st.expander("Show Advanced Metrics (ECG & Oldpeak)"):
        ex1, ex2 = st.columns(2)
        with ex1:
            resting_ecg = st.selectbox("Resting ECG Results", ["Normal", "ST", "LVH"])
        with ex2:
            oldpeak = st.number_input("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)

st.write("##") # Spacer

# 6. Prediction Logic
if st.button("GENERATE HEALTH REPORT"):
    # Pre-processing Data
    input_data = {col: 0 for col in expected_columns}
    input_data.update({
        'Age': age, 'RestingBP': resting_bp, 'Cholesterol': cholesterol,
        'FastingBS': fasting_bs, 'MaxHR': max_hr, 'Oldpeak': oldpeak
    })
    
    # Map Categorical Columns
    for prefix, val in [('Sex_', sex), ('ChestPainType_', chest_pain), 
                        ('RestingECG_', resting_ecg), ('ExerciseAngina_', exercise_angina), 
                        ('ST_Slope_', st_slope)]:
        if prefix + val in input_data:
            input_data[prefix + val] = 1

    # DataFrame and Scaling
    input_df = pd.DataFrame([input_data])[expected_columns]
    scaled_input = scaler.transform(input_df)
    prediction = model.predict(scaled_input)[0]

    # 7. Beautiful Result Display
    st.write("---")
    res_col1, res_col2, res_col3 = st.columns([1, 2, 1])
    
    with res_col2:
        if prediction == 1:
            st.error("## ⚠️ High Risk Detected")
            st.warning("The analysis suggests significant indicators of heart disease. We recommend scheduling a cardiovascular screening.")
        else:
            st.success("## ✅ Low Risk Detected")
            st.balloons()
            st.info("The analysis indicates your metrics are within a healthy range for these specific markers.")

# Footer
st.markdown("<br><hr><center><small>Managed AI Medical Tool v2.0 | Confidential Patient Data Processing</small></center>", unsafe_allow_html=True)