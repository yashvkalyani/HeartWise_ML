import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Heart Health AI Predictor",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .main-header { font-size: 2.5rem; font-weight: 700; color: #E63946; text-align: center; margin-bottom: 0.5rem; }
    .sub-header { font-size: 1.1rem; text-align: center; color: #6C757D; margin-bottom: 2rem; }
    .card { background-color: #F8F9FA; padding: 1.5rem; border-radius: 12px; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05); margin-bottom: 1rem; }
    .stButton>button {
        width: 100%; background: linear-gradient(135deg, #E63946 0%, #D62828 100%);
        color: white; border: none; padding: 0.75rem; font-size: 1.2rem; font-weight: 600;
        border-radius: 8px; transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #D62828 0%, #B71C1C 100%); color: white;
        box-shadow: 0 4px 12px rgba(230, 57, 70, 0.4);
    }
    </style>
""",
    unsafe_allow_html=True,
)


@st.cache_resource
def load_artifacts():
    possible_paths = [
        ("models/knn_heart_model.pkl", "models/scaler_heart.pkl", "models/columsn.pkl"),
        ("knn_heart_model.pkl", "scaler_heart.pkl", "columsn.pkl"),
        ("models/knn_model.pkl", "models/scaler.pkl", "models/columsn.pkl"),
        ("knn_model.pkl", "scaler.pkl", "columsn.pkl"),
    ]
    for model_path, scaler_path, col_path in possible_paths:
        try:
            return (
                joblib.load(model_path),
                joblib.load(scaler_path),
                joblib.load(col_path),
            )
        except FileNotFoundError:
            continue
    st.error(
        "🚨 Could not find the model files! Ensure `knn_heart_model.pkl`, `scaler_heart.pkl`, and `columsn.pkl` are in your directory."
    )
    return None, None, None


model, scaler, feature_columns = load_artifacts()

with st.sidebar:
    st.image(
        "https://cdn-icons-png.flaticon.com/512/2966/2966327.png", width=100
    )
    st.title("Model Details")
    st.markdown(
        "**Algorithm:** K-Nearest Neighbors (KNN)\n\n**Evaluation:** Optimized for accuracy\n\n**Inputs:** 11 Clinical Parameters"
    )
    st.divider()
    st.info(
        "ℹ️ **Disclaimer:** Intended for educational and predictive demonstration only. Always consult a medical professional for clinical evaluations."
    )

st.markdown(
    "<h1 class='main-header'>❤️ Heart Disease Risk Predictor</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p class='sub-header'>Fill in the clinical parameters below to evaluate heart disease risk using our K-Nearest Neighbors AI.</p>",
    unsafe_allow_html=True,
)

if model is not None and scaler is not None:
    st.subheader("💡 Don't have medical data? Try a sample profile:")
    sample_choice = st.selectbox(
        "Select a profile to autofill:",
        [
            "Custom Input",
            "Typical Healthy Individual",
            "Elevated Risk Patient",
        ],
        label_visibility="collapsed",
    )

    if sample_choice == "Typical Healthy Individual":
        def_age, def_bp, def_chol, def_hr, def_oldpeak = 30, 115, 180, 170, 0.0
        def_sex, def_fbs, def_exang = "Female", "No (≤ 120 mg/dl)", "No"
        def_cp = "ASY: Asymptomatic (No chest pain)"
        def_ecg = "Normal: Normal heart electrical activity"
        def_slope = "Up: Upsloping (Healthy response)"
    elif sample_choice == "Elevated Risk Patient":
        def_age, def_bp, def_chol, def_hr, def_oldpeak = 62, 160, 260, 110, 2.5
        def_sex, def_fbs, def_exang = "Male", "Yes (> 120 mg/dl)", "Yes"
        def_cp = "TA: Typical Angina (Classic chest pain from exertion)"
        def_ecg = "ST: ST-T Wave Abnormality (Minor irregularities)"
        def_slope = "Down: Downsloping (Abnormal response)"
    else:
        def_age, def_bp, def_chol, def_hr, def_oldpeak = 50, 120, 200, 150, 0.0
        def_sex, def_fbs, def_exang = "Male", "No (≤ 120 mg/dl)", "No"
        def_cp = "ASY: Asymptomatic (No chest pain)"
        def_ecg = "Normal: Normal heart electrical activity"
        def_slope = "Flat: Flat (Minimal change)"

    with st.expander("📖 Guide: Understanding Your Clinical Inputs"):
        st.markdown(
            """
        * **Fasting Blood Sugar (> 120 mg/dl):** Measures blood glucose after an overnight fast. High levels can indicate prediabetes or diabetes.
        * **Resting ECG:** Records electrical signals in the heart at rest to detect irregularities or past heart strain.
        * **Oldpeak:** An ECG measurement recorded during exercise stress testing. It tracks line depression (ST drop); a value of `0.0` is standard for healthy hearts, while higher numbers indicate strain under physical stress.
        * **ST Slope:** Describes the angle of the ECG trace as the heart recovers from peak exercise. An upsloping trace is standard and healthy.
        """
        )

    with st.form("patient_data_form"):
        col1, col2 = st.columns(2, gap="large")

        with col1:
            st.subheader("👤 Demographics & Vitals")
            age = st.slider("Age (years)", 18, 100, def_age)
            sex = st.selectbox(
                "Sex",
                options=["Male", "Female"],
                index=0 if def_sex == "Male" else 1,
            )
            resting_bp = st.number_input(
                "Resting Blood Pressure (mm Hg) — Normal: ~120",
                min_value=80,
                max_value=220,
                value=def_bp,
                help="Blood pressure while sitting quietly. Standard baseline is ~120/80 mm Hg.",
            )
            cholesterol = st.number_input(
                "Serum Cholesterol (mg/dl) — Desirable: < 200",
                min_value=80,
                max_value=600,
                value=def_chol,
                help="Total blood cholesterol. Readings under 200 mg/dl are considered desirable.",
            )
            max_hr = st.slider(
                "Maximum Heart Rate Achieved (bpm)",
                60,
                220,
                def_hr,
                help="Highest heart rate during maximum exertion. Roughly estimated as (220 minus age).",
            )
            fasting_bs = st.selectbox(
                "Fasting Blood Sugar > 120 mg/dl",
                options=["No (≤ 120 mg/dl)", "Yes (> 120 mg/dl)"],
                index=0 if "No" in def_fbs else 1,
                help="Indicates if blood sugar exceeds normal fasting levels.",
            )

        with col2:
            st.subheader("🩺 Clinical & ECG Findings")
            cp_options = [
                "ASY: Asymptomatic (No chest pain)",
                "ATA: Atypical Angina (Pain unrelated to heart stress)",
                "NAP: Non-Anginal Pain (Non-heart related pain)",
                "TA: Typical Angina (Classic chest pain from exertion)",
            ]
            chest_pain_type = st.selectbox(
                "Chest Pain Type",
                options=cp_options,
                index=cp_options.index(def_cp),
                help="Categorizes the type of chest discomfort experienced.",
            )

            ecg_options = [
                "Normal: Normal heart electrical activity",
                "ST: ST-T Wave Abnormality (Minor irregularities)",
                "LVH: Left Ventricular Hypertrophy (Chamber thickening)",
            ]
            resting_ecg = st.selectbox(
                "Resting ECG Results",
                options=ecg_options,
                index=ecg_options.index(def_ecg),
                help="Baseline electrical heart rhythm while at rest.",
            )

            exercise_angina = st.selectbox(
                "Exercise-Induced Angina (Chest Pain During Workout)",
                options=["No", "Yes"],
                index=0 if def_exang == "No" else 1,
                help="Did physical exertion trigger chest pain or pressure?",
            )

            oldpeak = st.number_input(
                "Oldpeak (Heart Stress During Exercise)",
                min_value=-2.0,
                max_value=7.0,
                value=def_oldpeak,
                step=0.1,
                help="ECG line depression induced by exercise. 0.0 is typical; higher values indicate strain.",
            )

            slope_options = [
                "Up: Upsloping (Healthy response)",
                "Flat: Flat (Minimal change)",
                "Down: Downsloping (Abnormal response)",
            ]
            st_slope = st.selectbox(
                "Peak Exercise ST Segment Slope",
                options=slope_options,
                index=slope_options.index(def_slope),
                help="The behavior of the ECG trace at peak exercise. Upsloping is healthy.",
            )

        st.divider()
        submit_btn = st.form_submit_button(
            "🔍 Predict Heart Disease Risk", use_container_width=True
        )

    if submit_btn:
        sex_m = 1 if sex == "Male" else 0
        fasting_bs_val = 1 if "Yes" in fasting_bs else 0
        exercise_angina_y = 1 if exercise_angina == "Yes" else 0
        cp_ata = 1 if "ATA" in chest_pain_type else 0
        cp_nap = 1 if "NAP" in chest_pain_type else 0
        cp_ta = 1 if "TA" in chest_pain_type else 0
        ecg_normal = 1 if "Normal" in resting_ecg else 0
        ecg_st = 1 if "ST:" in resting_ecg else 0
        slope_flat = 1 if "Flat" in st_slope else 0
        slope_up = 1 if "Up" in st_slope else 0

        input_dict = {
            "Age": age,
            "RestingBP": resting_bp,
            "Cholesterol": cholesterol,
            "FastingBS": fasting_bs_val,
            "MaxHR": max_hr,
            "Oldpeak": oldpeak,
            "Sex_M": sex_m,
            "ChestPainType_ATA": cp_ata,
            "ChestPainType_NAP": cp_nap,
            "ChestPainType_TA": cp_ta,
            "RestingECG_Normal": ecg_normal,
            "RestingECG_ST": ecg_st,
            "ExerciseAngina_Y": exercise_angina_y,
            "ST_Slope_Flat": slope_flat,
            "ST_Slope_Up": slope_up,
        }

        input_df = pd.DataFrame([input_dict])
        if feature_columns is not None:
            input_df = input_df[feature_columns]

        scaled_inputs = scaler.transform(input_df)
        prediction = model.predict(scaled_inputs)[0]
        prediction_proba = model.predict_proba(scaled_inputs)[0]

        st.markdown("### 📊 Assessment Analysis Results")
        res_col1, res_col2 = st.columns([1, 1], gap="medium")

        with res_col1:
            if prediction == 1:
                st.error("⚠️ **Elevated Risk Factors Detected**")
                st.markdown(
                    f"""
                    The model identified clinical patterns associated with a **higher statistical probability** of heart disease. 
                    * **AI Confidence Score:** `{prediction_proba[1]*100:.1f}%`
                    
                    **Recommended Next Steps:**
                    * Don't panic — this is an algorithmic calculation, not a clinical diagnosis.
                    * Share these readings with a doctor or cardiologist for a proper diagnostic evaluation.
                    """
                )
            else:
                st.success("✅ **Low Risk Factors Detected**")
                st.markdown(
                    f"""
                    The model predicts a **low statistical likelihood** of heart disease based on the provided vitals. 
                    * **AI Confidence Score:** `{prediction_proba[0]*100:.1f}%`
                    
                    **Tips to maintain heart health:**
                    * Keep a balanced diet low in saturated fats and monitor cholesterol yearly.
                    * Maintain regular cardiovascular exercise (at least 150 mins/week).
                    """
                )

        with res_col2:
            st.metric(
                label="Heart Disease Risk Factor Probability",
                value=f"{prediction_proba[1]*100:.1f}%",
                delta="Elevated Risk" if prediction == 1 else "Normal Baseline",
                delta_color="inverse" if prediction == 1 else "normal",
            )
            st.progress(float(prediction_proba[1]))