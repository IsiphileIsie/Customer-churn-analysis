import streamlit as st
from src.database import load_customer_data

# Configure the Streamlit application
st.set_page_config(
    page_title="Customer Churn Analysis",
    page_icon="📊",
    layout="wide"
)

# Load customer data
df = load_customer_data()

# Dashboard title
st.title("Customer Churn Analysis")

st.write(
    """
    Welcome to the Customer Churn Analysis Dashboard.

    Explore customer churn patterns, statistical insights,
    and machine learning predictions to better understand
    customer retention.
    """
)

# Customer Overview
st.subheader("Customer Overview")

total_customers = len(df)

customers_churned = (df["Churn"] == "Yes").sum()

customers_retained = (df["Churn"] == "No").sum()

churn_rate = (customers_churned / total_customers) * 100

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Customers", f"{total_customers:,}")

with col2:
    st.metric("Customers Churned", f"{customers_churned:,}")

with col3:
    st.metric("Customers Retained", f"{customers_retained:,}")

with col4:
    st.metric("Churn Rate", f"{churn_rate:.2f}%")

# Dashboard guidance
st.subheader("Explore the Analysis")

st.write(
    """
    Use the navigation menu on the left to explore:

    - Exploratory Data Analysis
    - Statistical Analysis
    - Machine Learning
    - Customer Explorer
    """
)
