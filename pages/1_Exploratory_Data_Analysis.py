
import streamlit as st
from src.database import load_customer_data

# Load customer data
df = load_customer_data()

# Page title
st.title("Exploratory Data Analysis")

st.write(
    """
    Explore customer churn patterns across different customer
    attributes to identify factors associated with customer retention.
    """
)

# Customer churn distribution
st.subheader("Customer Churn Distribution")

churn_counts = df["Churn"].value_counts()

st.bar_chart(churn_counts)

# Churn rate by contract type
st.subheader("Customer Churn Rate by Contract Type")

contract_churn = (
    df.groupby("Contract")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Rate")
)

st.bar_chart(
    contract_churn,
    x="Contract",
    y="Churn Rate"
)

# Churn rate by gender
st.subheader("Customer Churn Rate by Gender")

gender_churn = (
    df.groupby("gender")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Rate")
)

st.bar_chart(
    gender_churn,
    x="gender",
    y="Churn Rate"
)

# Churn rate by senior citizen status
st.subheader("Customer Churn Rate by Senior Citizen Status")

senior_churn = (
    df.groupby("SeniorCitizen")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Rate")
)

senior_churn["SeniorCitizen"] = senior_churn["SeniorCitizen"].map({
    0: "Non-Senior Citizens",
    1: "Senior Citizens"
})

st.bar_chart(
    senior_churn,
    x="SeniorCitizen",
    y="Churn Rate"
)

# Churn rate by payment method
st.subheader("Customer Churn Rate by Payment Method")

payment_churn = (
    df.groupby("PaymentMethod")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Rate")
)

st.bar_chart(
    payment_churn,
    x="PaymentMethod",
    y="Churn Rate"
)
