import streamlit as st
from src.database import load_customer_data

# Load customer data
df = load_customer_data()

# Page title
st.title("Customer Explorer")

st.write(
    """
    Explore individual customer records using interactive
    filters to investigate customer characteristics and churn status.
    """
)

# Customer filters
st.subheader("Filter Customers")

col1, col2 = st.columns(2)

with col1:
    contract_filter = st.selectbox(
        "Contract Type",
        ["All"] + sorted(df["Contract"].unique().tolist())
    )

with col2:
    churn_filter = st.selectbox(
        "Churn Status",
        ["All", "Yes", "No"]
    )

# Apply filters
filtered_df = df.copy()

if contract_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Contract"] == contract_filter
    ]

if churn_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Churn"] == churn_filter
    ]

# Display filtered customer data
st.subheader("Customer Records")

st.write(f"Number of matching customers: {len(filtered_df):,}")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)
