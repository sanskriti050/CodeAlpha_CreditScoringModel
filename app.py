import streamlit as st
import pandas as pd
import joblib

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Credit Scoring Prediction",
    page_icon="💳",
    layout="wide"
)
# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main{
    background-color:#f5f7fa;
}

.stButton>button{
    width:100%;
    background:#1f77b4;
    color:white;
    border-radius:10px;
    height:50px;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#0d47a1;
    color:white;
}

div[data-testid="metric-container"]{
    border-radius:15px;
    padding:15px;
    background:#ffffff;
    box-shadow:0px 3px 10px rgba(0,0,0,0.15);
}

h1{
    color:#0d47a1;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD MODEL ----------------
model = joblib.load("credit_scoring_model.pkl")
encoders = joblib.load("label_encoders.pkl")

# ---------------- TITLE ----------------
st.markdown("""
# 💳 Credit Scoring Prediction System
### Predict whether a customer has **Good** or **Bad** Credit Risk
---
""")

st.info(
"""
This application predicts whether a customer has **Good Credit Risk**
or **Bad Credit Risk** using a Machine Learning model trained on the
German Credit Dataset.
"""
)

st.sidebar.title("💳 Credit Scoring System")

st.sidebar.success("Machine Learning Internship Project")

st.sidebar.markdown("---")

st.sidebar.write("### 🤖 Model Used")
st.sidebar.info("Random Forest Classifier")

st.sidebar.write("### 📊 Dataset")
st.sidebar.info("German Credit Dataset")

st.sidebar.write("### ✨ Features")
st.sidebar.write("""
✔ Credit History

✔ Savings Account

✔ Employment

✔ Housing

✔ Credit Amount

✔ Loan Duration

✔ Age

✔ Job

✔ Telephone

✔ Foreign Worker
""")

st.sidebar.markdown("---")

st.sidebar.write("### 👩‍💻 Developed By")
st.sidebar.success("Sanskriti Agarwal")

st.sidebar.caption("CodeAlpha Machine Learning Internship")

# ---------------- INPUT FORM ----------------

st.header("Customer Information")

col1, col2 = st.columns(2)

with col1:

    status_account = st.selectbox(
        "Status of Existing Checking Account",
        encoders["status_account"].classes_
    )

    month_duration = st.number_input(
        "Loan Duration (Months)",
        min_value=1,
        max_value=100,
        value=12
    )

    credit_history = st.selectbox(
        "Credit History",
        encoders["credit_history"].classes_
    )

    purpose = st.selectbox(
        "Purpose",
        encoders["purpose"].classes_
    )

    credit_amount = st.number_input(
        "Credit Amount",
        min_value=100,
        value=5000
    )

    status_savings = st.selectbox(
        "Savings Account",
        encoders["status_savings"].classes_
    )

    years_employment = st.selectbox(
        "Employment",
        encoders["years_employment"].classes_
    )

    payment_to_income_ratio = st.slider(
        "Installment Rate",
        1,
        4,
        2
    )

    status_and_sex = st.selectbox(
        "Gender & Marital Status",
        encoders["status_and_sex"].classes_
    )

    secondary_obligor = st.selectbox(
        "Secondary Obligor",
        encoders["secondary_obligor"].classes_
    )

with col2:

    residence_since = st.slider(
        "Residence Since (Years)",
        1,
        4,
        2
    )

    collateral = st.selectbox(
        "Collateral",
        encoders["collateral"].classes_
    )

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=100,
        value=30
    )

    other_installment_plans = st.selectbox(
        "Other Installment Plans",
        encoders["other_installment_plans"].classes_
    )

    housing = st.selectbox(
        "Housing",
        encoders["housing"].classes_
    )

    n_credits = st.slider(
        "Number of Existing Credits",
        1,
        4,
        1
    )

    job = st.selectbox(
        "Job",
        encoders["job"].classes_
    )

    n_guarantors = st.slider(
        "Number of Dependents",
        1,
        2,
        1
    )

    telephone = st.selectbox(
        "Telephone",
        encoders["telephone"].classes_
    )

    is_foreign_worker = st.selectbox(
        "Foreign Worker",
        encoders["is_foreign_worker"].classes_
    )

predict = st.button("🔍 Predict Credit Risk", use_container_width=True)

# ---------------- PREDICTION ----------------

if predict:

    # Encode categorical inputs
    input_data = {
        "status_account": encoders["status_account"].transform([status_account])[0],
        "month_duration": month_duration,
        "credit_history": encoders["credit_history"].transform([credit_history])[0],
        "purpose": encoders["purpose"].transform([purpose])[0],
        "credit_amount": credit_amount,
        "status_savings": encoders["status_savings"].transform([status_savings])[0],
        "years_employment": encoders["years_employment"].transform([years_employment])[0],
        "payment_to_income_ratio": payment_to_income_ratio,
        "status_and_sex": encoders["status_and_sex"].transform([status_and_sex])[0],
        "secondary_obligor": encoders["secondary_obligor"].transform([secondary_obligor])[0],
        "residence_since": residence_since,
        "collateral": encoders["collateral"].transform([collateral])[0],
        "age": age,
        "other_installment_plans": encoders["other_installment_plans"].transform([other_installment_plans])[0],
        "housing": encoders["housing"].transform([housing])[0],
        "n_credits": n_credits,
        "job": encoders["job"].transform([job])[0],
        "n_guarantors": n_guarantors,
        "telephone": encoders["telephone"].transform([telephone])[0],
        "is_foreign_worker": encoders["is_foreign_worker"].transform([is_foreign_worker])[0]
    }

    input_df = pd.DataFrame([input_data])

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0]

    st.markdown("---")

    st.subheader("Prediction Result")

    if prediction == 1:

        st.success("✅ GOOD CREDIT RISK")

        st.metric(
            "Confidence",
            f"{probability[1]*100:.2f}%"
        )

    else:

        st.error("❌ BAD CREDIT RISK")

        st.metric(
            "Confidence",
            f"{probability[0]*100:.2f}%"
        )

    st.markdown("---")

    st.subheader("Prediction Probability")

    st.progress(float(max(probability)))

    st.write(f"Good Credit Probability : **{probability[1]*100:.2f}%**")
    st.write(f"Bad Credit Probability : **{probability[0]*100:.2f}%**")


# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
"""
<div style='text-align:center;'>

### 💳 Credit Scoring Prediction System

Machine Learning Internship Project

Developed using

Python | Streamlit | Scikit-Learn | Random Forest

</div>
""",
unsafe_allow_html=True
)