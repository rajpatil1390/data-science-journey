import os
import pickle
from datetime import datetime

import numpy as np
import streamlit as st

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Faculty Salary Predictor",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ----------------------------
# CONSTANTS
# ----------------------------
# Use a path relative to this script so the app works on any machine,
# not just the one it was originally built on.
MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "linear_regression_model.pkl")
MIN_EXPERIENCE = 0.0
MAX_EXPERIENCE = 40.0


# ----------------------------
# MODEL LOADING (cached, with error handling)
# ----------------------------
@st.cache_resource(show_spinner="Loading model...")
def load_model(path: str):
    if not os.path.exists(path):
        return None
    with open(path, "rb") as f:
        return pickle.load(f)


model = load_model(MODEL_PATH)

# ----------------------------
# CUSTOM CSS
# ----------------------------
st.markdown(
    """
<style>
.main {
    background-color: #f5f7fa;
}
.title {
    text-align: center;
    color: #60A5FA;
    font-size: 42px;
    font-weight: bold;
    margin-bottom: 0px;
}
.subtitle {
    text-align: center;
    color: #B0B8C4;
    font-size: 18px;
    margin-bottom: 30px;
}
.prediction-box {
    background: linear-gradient(90deg,#2563EB,#1D4ED8);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    color: white;
    font-size: 28px;
    font-weight: bold;
}
.prediction-caption {
    text-align: center;
    color: #888;
    font-size: 13px;
    margin-top: 8px;
}
.footer {
    text-align: center;
    color: gray;
    margin-top: 50px;
    font-size: 13px;
}
</style>
""",
    unsafe_allow_html=True,
)

# ----------------------------
# HEADER
# ----------------------------
st.markdown('<div class="title">🎓 Faculty Salary Prediction System</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Predict faculty salary based on years of teaching '
    "experience using Machine Learning</div>",
    unsafe_allow_html=True,
)

# ----------------------------
# SIDEBAR
# ----------------------------
st.sidebar.header("About This Project")
st.sidebar.info(
    """
**Model:** Linear Regression
**Input:** Years of Experience
**Output:** Predicted Salary
**Domain:** Faculty Salary Prediction
**Developed by:** Raj Patil
"""
)

if model is not None:
    st.sidebar.success("✅ Model loaded successfully")
else:
    st.sidebar.error("⚠️ Model file not found")
    st.sidebar.caption(f"Expected at:\n`{MODEL_PATH}`")

# ----------------------------
# STOP EARLY IF MODEL FAILED TO LOAD
# ----------------------------
if model is None:
    st.error(
        "The prediction model could not be loaded. Please make sure "
        f"`linear_regression_model.pkl` is placed in the same folder as this app "
        f"(`{os.path.dirname(MODEL_PATH)}`), then restart the app."
    )
    st.stop()

# ----------------------------
# INPUT SECTION
# ----------------------------
st.subheader("Enter Faculty Details")

col1, col2 = st.columns([3, 1])
with col1:
    years_experience = st.slider(
        "Years of Teaching Experience",
        min_value=MIN_EXPERIENCE,
        max_value=MAX_EXPERIENCE,
        value=5.0,
        step=0.5,
    )
with col2:
    years_experience = st.number_input(
        "Or type exact value",
        min_value=MIN_EXPERIENCE,
        max_value=MAX_EXPERIENCE,
        value=years_experience,
        step=0.5,
    )

st.write(f"Selected Experience: **{years_experience} years**")

# ----------------------------
# PREDICTION
# ----------------------------
if st.button("🔍 Predict Faculty Salary", use_container_width=True, type="primary"):
    try:
        input_data = np.array([[years_experience]])
        prediction = model.predict(input_data)
        salary = float(prediction[0])

        if salary < 0:
            st.warning(
                "The model produced a negative salary estimate, which isn't "
                "meaningful in this context. This can happen for inputs far "
                "outside the range the model was trained on."
            )
        else:
            st.markdown(
                f"""
                <div class="prediction-box">
                    Predicted Annual Salary<br>
                    ₹ {salary:,.2f}
                </div>
                <div class="prediction-caption">
                    Based on {years_experience} years of experience ·
                    generated {datetime.now().strftime("%d %b %Y, %I:%M %p")}
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.success("Prediction completed successfully!")

    except Exception as e:
        st.error(f"Something went wrong while generating the prediction: {e}")

# ----------------------------
# INFORMATION SECTION
# ----------------------------
st.markdown("---")
st.subheader("📊 Model Information")
st.write(
    """
This machine learning application predicts faculty salary using:
- **Algorithm:** Linear Regression
- **Feature:** Years of Experience
- **Target:** Salary
- **Framework:** Streamlit
- **Language:** Python
"""
)

with st.expander("ℹ️ How to use this app"):
    st.write(
        """
        1. Set the years of teaching experience using the slider or the number input.
        2. Click **Predict Faculty Salary**.
        3. The estimated annual salary will appear below the button.

        Note: predictions are estimates from a statistical model and should be
        used for reference only, not as a guarantee of actual salary.
        """
    )

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")
st.markdown(
    """
    <div class="footer">
        Developed by <b>Raj Patil</b><br>
        Department of Data Science
    </div>
    """,
    unsafe_allow_html=True,
)