
import streamlit as st
import joblib
import pandas as pd
from pathlib import Path

# -----------------------------------
# 1. Application Configuration
# -----------------------------------

st.set_page_config(
    page_title="Water Quality Prediction",
    page_icon="💧",
    layout="wide"
)

# -----------------------------------
# 2. Load Trained Model
# -----------------------------------

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "water_quality_model.pkl"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    model = load_model()
except Exception as e:
    st.error(f"Unable to load the trained model: {e}")
    st.stop()

# -----------------------------------
# 3. Application Header
# -----------------------------------

st.title("💧 Water Quality Prediction System")

st.markdown(
    """
    ### Predict Water Potability Using Machine Learning

    Enter the water quality measurements below to obtain
    a prediction from the trained machine learning model.
    """
)

st.divider()

# -----------------------------------
# 4. Input Form
# -----------------------------------

st.subheader("Enter Water Quality Measurements")

with st.form("water_quality_form"):

    col1, col2, col3 = st.columns(3)

    with col1:
        ph = st.number_input(
            "pH",
            min_value=0.0,
            max_value=14.0,
            value=7.0,
            step=0.1
        )

        hardness = st.number_input(
            "Hardness",
            min_value=0.0,
            value=196.0,
            step=1.0
        )

        solids = st.number_input(
            "Solids",
            min_value=0.0,
            value=20000.0,
            step=100.0
        )

    with col2:
        chloramines = st.number_input(
            "Chloramines",
            min_value=0.0,
            value=7.0,
            step=0.1
        )

        sulfate = st.number_input(
            "Sulfate",
            min_value=0.0,
            value=333.0,
            step=1.0
        )

        conductivity = st.number_input(
            "Conductivity",
            min_value=0.0,
            value=420.0,
            step=1.0
        )

    with col3:
        organic_carbon = st.number_input(
            "Organic Carbon",
            min_value=0.0,
            value=14.0,
            step=0.1
        )

        trihalomethanes = st.number_input(
            "Trihalomethanes",
            min_value=0.0,
            value=66.0,
            step=0.1
        )

        turbidity = st.number_input(
            "Turbidity",
            min_value=0.0,
            value=4.0,
            step=0.1
        )

    submit = st.form_submit_button(
        "🔍 Predict Water Potability",
        use_container_width=True
    )

# -----------------------------------
# 5. Prediction
# -----------------------------------

if submit:

    input_data = pd.DataFrame(
        [[
            ph,
            hardness,
            solids,
            chloramines,
            sulfate,
            conductivity,
            organic_carbon,
            trihalomethanes,
            turbidity
        ]],
        columns=[
            "ph",
            "Hardness",
            "Solids",
            "Chloramines",
            "Sulfate",
            "Conductivity",
            "Organic_carbon",
            "Trihalomethanes",
            "Turbidity"
        ]
    )

    try:
        prediction = model.predict(input_data)[0]

        probabilities = model.predict_proba(input_data)[0]

        classes = list(model.classes_)

        non_potable_index = classes.index(0)
        potable_index = classes.index(1)

        non_potable_probability = (
            probabilities[non_potable_index] * 100
        )

        potable_probability = (
            probabilities[potable_index] * 100
        )

        st.divider()

        st.subheader("Prediction Results")

        if prediction == 1:
            st.success(
                "Model Prediction: Potable"
            )
        else:
            st.warning(
                "Model Prediction: Non-potable"
            )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Potable Class Score",
                f"{potable_probability:.2f}%"
            )

        with col2:
            st.metric(
                "Non-potable Class Score",
                f"{non_potable_probability:.2f}%"
            )

        st.info(
            """
            These percentages represent the model's estimated
            class probabilities, not laboratory measurements
            or verified drinking-water safety probabilities.
            """
        )

    except Exception as e:
        st.error(f"Prediction failed: {e}")

# -----------------------------------
# 6. Disclaimer
# -----------------------------------

st.divider()

st.caption(
    """
    Disclaimer: This application is an educational machine
    learning project. Its predictions cannot certify that
    water is safe or unsafe for drinking. Actual drinking-water
    safety must be determined through appropriate laboratory
    testing against applicable water quality standards.
    """
)

st.caption("Water Quality Prediction | Machine Learning Project")
