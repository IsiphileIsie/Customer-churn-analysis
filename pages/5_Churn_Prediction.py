
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


# --------------------------------------------------
# Load saved model and preprocessor
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"


@st.cache_resource
def load_prediction_artifacts():
    model = joblib.load(
        MODEL_DIR / "balanced_logistic_regression.joblib"
    )

    preprocessor = joblib.load(
        MODEL_DIR / "churn_preprocessor.joblib"
    )

    return model, preprocessor


model, preprocessor = load_prediction_artifacts()


# --------------------------------------------------
# Page introduction
# --------------------------------------------------

st.title("Customer Churn Prediction")

st.write(
    """
    Predict whether a customer is likely to leave the company
    using the trained Balanced Logistic Regression model.

    Enter the customer's information below to generate a prediction
    and assess their estimated churn probability.
    """
)

st.divider()

st.info(
    "Complete the three sections below and select **Predict Customer Churn** "
    "to generate a prediction."
)


# --------------------------------------------------
# Prediction form
# --------------------------------------------------

with st.form("churn_prediction_form"):

    # ----------------------------------------------
    # 1. Customer Information
    # ----------------------------------------------

    st.subheader("1. Customer Information")

    with st.container(border=True):

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            gender = st.selectbox(
                "Gender",
                ["Female", "Male"]
            )

        with col2:
            senior_citizen = st.selectbox(
                "Senior Citizen",
                [0, 1],
                format_func=lambda x: "Yes" if x == 1 else "No"
            )

        with col3:
            partner = st.selectbox(
                "Partner",
                ["Yes", "No"]
            )

        with col4:
            dependents = st.selectbox(
                "Dependents",
                ["Yes", "No"]
            )


    # ----------------------------------------------
    # 2. Services
    # ----------------------------------------------

    st.divider()
    st.subheader("2. Customer Services")

    with st.container(border=True):

        st.markdown("**Phone and Internet Services**")

        col1, col2, col3 = st.columns(3)

        with col1:
            phone_service = st.selectbox(
                "Phone Service",
                ["Yes", "No"]
            )

        with col2:
            multiple_lines = st.selectbox(
                "Multiple Lines",
                ["No", "Yes", "No phone service"]
            )

        with col3:
            internet_service = st.selectbox(
                "Internet Service",
                ["DSL", "Fiber optic", "No"]
            )

        st.divider()

        st.markdown("**Additional Services**")

        col1, col2, col3 = st.columns(3)

        with col1:
            online_security = st.selectbox(
                "Online Security",
                ["No", "Yes", "No internet service"]
            )

            online_backup = st.selectbox(
                "Online Backup",
                ["No", "Yes", "No internet service"]
            )

        with col2:
            device_protection = st.selectbox(
                "Device Protection",
                ["No", "Yes", "No internet service"]
            )

            tech_support = st.selectbox(
                "Tech Support",
                ["No", "Yes", "No internet service"]
            )

        with col3:
            streaming_tv = st.selectbox(
                "Streaming TV",
                ["No", "Yes", "No internet service"]
            )

            streaming_movies = st.selectbox(
                "Streaming Movies",
                ["No", "Yes", "No internet service"]
            )


    # ----------------------------------------------
    # 3. Account Information
    # ----------------------------------------------

    st.divider()
    st.subheader("3. Account Information")

    with st.container(border=True):

        col1, col2, col3 = st.columns(3)

        with col1:
            tenure = st.number_input(
                "Tenure (months)",
                min_value=0,
                max_value=72,
                value=12,
                step=1
            )

            contract = st.selectbox(
                "Contract Type",
                ["Month-to-month", "One year", "Two year"]
            )

        with col2:
            monthly_charges = st.number_input(
                "Monthly Charges",
                min_value=18.25,
                max_value=118.75,
                value=70.00,
                step=1.00
            )

            paperless_billing = st.selectbox(
                "Paperless Billing",
                ["Yes", "No"]
            )

        with col3:
            total_charges = st.number_input(
                "Total Charges",
                min_value=0.0,
                max_value=8684.80,
                value=840.00,
                step=10.00
            )

            payment_method = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)"
                ]
            )


    # ----------------------------------------------
    # Prediction button
    # ----------------------------------------------

    st.divider()

    predict_button = st.form_submit_button(
        "Predict Customer Churn",
        type="primary",
        use_container_width=True
    )


# --------------------------------------------------
# Generate prediction
# --------------------------------------------------

if predict_button:

    # Create input DataFrame
    customer_data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }])

    # Apply fitted preprocessing
    customer_processed = preprocessor.transform(customer_data)

    # Predict customer churn
    prediction = model.predict(customer_processed)[0]

    # Extract probability for the Yes class
    probabilities = model.predict_proba(customer_processed)[0]

    churn_index = list(model.classes_).index("Yes")
    churn_probability = probabilities[churn_index]

    # ----------------------------------------------
    # Display prediction results
    # ----------------------------------------------

    st.divider()
    st.header("Prediction Results")

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Predicted Customer Outcome**")

            if prediction == "Yes":
                st.error(
                    "Customer Likely to Churn",
                    icon="⚠️"
                )
            else:
                st.success(
                    "Customer Likely to Stay",
                    icon="✅"
                )

        with col2:
            st.metric(
                "Estimated Churn Probability",
                f"{churn_probability:.2%}"
            )

            st.progress(float(churn_probability))

    # ----------------------------------------------
    # Interpretation
    # ----------------------------------------------

    st.subheader("Prediction Interpretation")

    if prediction == "Yes":
        st.warning(
            """
            The model identifies this customer as being at risk of
            churning. The company could consider targeted retention
            strategies to improve customer satisfaction and retention.
            """
        )

    else:
        st.success(
            """
            The model predicts that this customer is likely to stay.
            However, continued monitoring and customer engagement
            remain important for maintaining retention.
            """
        )

    st.caption(
        """
        Note: The prediction is based on the trained Balanced Logistic
        Regression model. Its probability estimates may not be perfectly
        calibrated and should not be interpreted as guaranteed outcomes.
        """
    )
