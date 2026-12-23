
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page title
st.title("Statistical Analysis")

st.write(
    """
    This section presents statistical tests conducted to investigate
    relationships between customer characteristics and churn.

    The results help determine which factors are statistically
    associated with customer churn.
    """
)

st.header("Categorical Variables: Chi-Square Tests")

st.write(
    """
    Chi-square tests of independence were conducted to investigate
    whether relationships exist between categorical customer
    characteristics and customer churn.

    These tests help identify which customer attributes are
    statistically associated with churn.
    """
)


# -----------------------------------------
# Chi-square Test: Contract Type and Churn
# -----------------------------------------

with st.container(border=True):

    st.subheader("Contract Type and Customer Churn")

    # Business question
    st.markdown("#### What did we investigate?")

    st.write(
        """
        We investigated whether customer contract type is associated
        with customer churn.
        """
    )

    # Findings
    st.markdown("#### What did we find?")

    st.success(
        """
        Contract type is significantly associated with customer churn.
        Customers with different contract arrangements demonstrate
        different churn patterns.
        """
    )

    # Business implication
    st.markdown("#### Why does this matter?")

    st.write(
        """
        The business could investigate retention strategies targeting
        customers on month-to-month contracts, as these customers
        demonstrated considerably higher churn rates during exploratory
        data analysis.
        """
    )

    # Technical results
    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Chi-square Statistic", "1184.597")
            st.metric("Degrees of Freedom", "2")

        with col2:
            st.metric("P-value", "5.863e-258")
            st.metric("Significance Level", "0.05")


# -----------------------------------------
# Chi-square Test: Payment Method and Churn
# -----------------------------------------

with st.container(border=True):

    st.subheader("Payment Method and Customer Churn")

    st.markdown("#### What did we investigate?")
    st.write("Whether payment method is associated with customer churn.")

    st.markdown("#### What did we find?")
    st.success(
        "Payment method is significantly associated with customer churn."
    )

    st.markdown("#### Why does this matter?")
    st.write(
        "The business can investigate whether certain payment methods "
        "are associated with greater customer retention risk."
    )

    # Technical results
    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Chi-square Statistic", "648.142")
            st.metric("Degrees of Freedom", "3")

        with col2:
            st.metric("P-value", "3.682e-140")
            st.metric("Significance Level", "0.05")


# -----------------------------------------
# Chi-square Test: Internet Service and Churn
# -----------------------------------------

with st.container(border=True):

    st.subheader("Internet Service and Customer Churn")

    st.markdown("#### What did we investigate?")
    st.write("Whether internet service type is associated with customer churn.")

    st.markdown("#### What did we find?")
    st.success(
        "Internet service type is significantly associated with customer churn."
    )

    st.markdown("#### Why does this matter?")
    st.write(
        "The business can investigate whether customers using different "
        "internet services experience different levels of churn."
    )

    # Technical results
    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Chi-square Statistic", "732.310")
            st.metric("Degrees of Freedom", "2")

        with col2:
            st.metric("P-value", "9.572e-160")
            st.metric("Significance Level", "0.05")


# -----------------------------------------
# Chi-square Test: Online Security and Churn
# -----------------------------------------

with st.container(border=True):

    st.subheader("Online Security and Customer Churn")

    st.markdown("#### What did we investigate?")
    st.write(
        "Whether online security subscription status is associated with customer churn."
    )

    st.markdown("#### What did we find?")
    st.success(
        "Online security subscription status is significantly associated "
        "with customer churn."
    )

    st.markdown("#### Why does this matter?")
    st.write(
        "The business can investigate whether offering online security "
        "services could form part of its customer retention strategy."
    )

    # Technical results
    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Chi-square Statistic", "849.999")
            st.metric("Degrees of Freedom", "2")

        with col2:
            st.metric("P-value", "2.661e-185")
            st.metric("Significance Level", "0.05")


# -----------------------------------------
# Chi-square Test: Technical Support and Churn
# -----------------------------------------

with st.container(border=True):

    st.subheader("Technical Support and Customer Churn")

    st.markdown("#### What did we investigate?")
    st.write(
        "Whether technical support subscription status is associated with customer churn."
    )

    st.markdown("#### What did we find?")
    st.success(
        "Technical support subscription status is significantly associated "
        "with customer churn."
    )

    st.markdown("#### Why does this matter?")
    st.write(
        "The business can investigate whether improving technical support "
        "services could help address customer retention challenges."
    )

    # Technical results
    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Chi-square Statistic", "828.197")
            st.metric("Degrees of Freedom", "2")

        with col2:
            st.metric("P-value", "1.443e-180")
            st.metric("Significance Level", "0.05")


# -----------------------------------------
# Chi-square Test: Paperless Billing and Churn
# -----------------------------------------

with st.container(border=True):

    st.subheader("Paperless Billing and Customer Churn")

    st.markdown("#### What did we investigate?")
    st.write("Whether paperless billing status is associated with customer churn.")

    st.markdown("#### What did we find?")
    st.success(
        "Paperless billing status is significantly associated with customer churn."
    )

    st.markdown("#### Why does this matter?")
    st.write(
        "The business can investigate whether billing preferences "
        "are useful indicators when analysing customer churn."
    )

    # Technical results
    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Chi-square Statistic", "258.278")
            st.metric("Degrees of Freedom", "1")

        with col2:
            st.metric("P-value", "4.073e-58")
            st.metric("Significance Level", "0.05")


# -----------------------------------------
# Chi-square Test: Senior Citizen Status and Churn
# -----------------------------------------

with st.container(border=True):

    st.subheader("Senior Citizen Status and Customer Churn")

    st.markdown("#### What did we investigate?")
    st.write("Whether senior citizen status is associated with customer churn.")

    st.markdown("#### What did we find?")
    st.success(
        "Senior citizen status is significantly associated with customer churn."
    )

    st.markdown("#### Why does this matter?")
    st.write(
        "The business can investigate whether different age-related "
        "customer segments require different retention approaches."
    )

    # Technical results
    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Chi-square Statistic", "159.426")
            st.metric("Degrees of Freedom", "1")

        with col2:
            st.metric("P-value", "1.510e-36")
            st.metric("Significance Level", "0.05")


# -----------------------------------------
# Chi-square Test: Partner Status and Churn
# -----------------------------------------

with st.container(border=True):

    st.subheader("Partner Status and Customer Churn")

    st.markdown("#### What did we investigate?")
    st.write("Whether partner status is associated with customer churn.")

    st.markdown("#### What did we find?")
    st.success(
        "Partner status is significantly associated with customer churn."
    )

    st.markdown("#### Why does this matter?")
    st.write(
        "The business can investigate whether household or relationship "
        "characteristics provide useful information for customer retention analysis."
    )

    # Technical results
    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Chi-square Statistic", "158.733")
            st.metric("Degrees of Freedom", "1")

        with col2:
            st.metric("P-value", "2.140e-36")
            st.metric("Significance Level", "0.05")


# -----------------------------------------
# Chi-square Test: Dependents and Churn
# -----------------------------------------

with st.container(border=True):

    st.subheader("Dependents and Customer Churn")

    st.markdown("#### What did we investigate?")
    st.write("Whether dependent status is associated with customer churn.")

    st.markdown("#### What did we find?")
    st.success(
        "Dependent status is significantly associated with customer churn."
    )

    st.markdown("#### Why does this matter?")
    st.write(
        "The business can investigate whether customers with different "
        "household responsibilities demonstrate different churn patterns."
    )

    # Technical results
    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Chi-square Statistic", "189.129")
            st.metric("Degrees of Freedom", "1")

        with col2:
            st.metric("P-value", "4.925e-43")
            st.metric("Significance Level", "0.05")



# Numerical Variables: Mann-Whitney U Tests

st.header("Numerical Variables: Mann–Whitney U Tests")

st.write(
    """
    Mann–Whitney U tests were conducted to determine whether
    numerical customer characteristics differ between customers
    who churned and customers who stayed.
    """
)

with st.container(border=True):

    st.subheader("1. Tenure and Customer Churn")

    st.write("**What did we investigate?**")

    st.write(
        """
        We investigated whether the length of time customers have
        been with the company differs between customers who churned
        and customers who stayed.
        """
    )

    st.write("**What did we find?**")

    st.success(
        """
        Customers who churned tend to have lower tenure than
        customers who stayed. The difference is statistically
        significant (p-value < 0.05).
        """
    )

    st.write("**Why does this matter?**")

    st.write(
        """
        This suggests that newer customers may be more vulnerable
        to churn, highlighting the importance of customer
        onboarding and early retention efforts.
        """
    )

    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        col1.metric(
            "Mann–Whitney U Statistic",
            "2,515,538.0"
        )

        col2.metric(
            "P-value",
            "1.21 × 10⁻²⁰⁸"
        )

        st.write("**Significance level (α):** 0.05")



with st.container(border=True):

    st.subheader("2. MonthlyCharges and Customer Churn")

    st.write("**What did we investigate?**")

    st.write(
        """
        We investigated whether monthly charges differ between
        customers who churned and customers who stayed.
        """
    )

    st.write("**What did we find?**")

    st.success(
        """
        Customers who churned tend to have higher monthly charges
        than customers who stayed. The difference is statistically
        significant (p-value < 0.05).
        """
    )

    st.write("**Why does this matter?**")

    st.write(
        """
        Higher monthly charges may be associated with a greater
        likelihood of churn. Reviewing pricing and service value
        could help the company identify potential retention risks.
        """
    )

    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        col1.metric(
            "Mann–Whitney U Statistic",
            "6,003,125.5"
        )

        col2.metric(
            "P-value",
            "1.66 × 10⁻⁵⁴"
        )

        st.write("**Significance level (α):** 0.05")



with st.container(border=True):

    st.subheader("3. TotalCharges and Customer Churn")

    st.write("**What did we investigate?**")

    st.write(
        """
        We investigated whether total charges differ between
        customers who churned and customers who stayed.
        """
    )

    st.write("**What did we find?**")

    st.success(
        """
        Customers who churned tend to have lower total charges
        than customers who stayed. The difference is statistically
        significant (p-value < 0.05).
        """
    )

    st.write("**Why does this matter?**")

    st.write(
        """
        Lower total charges may reflect shorter customer
        relationships. This highlights the importance of
        understanding customer tenure when interpreting
        accumulated charges.
        """
    )

    with st.expander("View Technical Results"):

        col1, col2 = st.columns(2)

        col1.metric(
            "Mann–Whitney U Statistic",
            "3,381,224.0"
        )

        col2.metric(
            "P-value",
            "2.84 × 10⁻⁸³"
        )

        st.write("**Significance level (α):** 0.05")



# Association Strength: Cramér's V

st.header("Association Strength: Cramér's V")

st.write(
    """
    Cramér's V was calculated to measure the strength of association
    between categorical customer characteristics and customer churn.

    While Chi-square tests determine whether a statistically
    significant association exists, Cramér's V helps establish
    how strong that association is.
    """
)

with st.container(border=True):

    st.subheader("Cramér's V Results")

    st.write(
        """
        The results indicate that Contract has the strongest
        association with customer churn, followed by OnlineSecurity,
        TechSupport, InternetService and PaymentMethod.

        PaperlessBilling, Dependents, SeniorCitizen and Partner
        demonstrate comparatively weaker associations with
        customer churn.
        """
    )

    # Cramér's V values
    cramers_v = {
        "Contract": 0.410116,
        "OnlineSecurity": 0.347400,
        "TechSupport": 0.342916,
        "InternetService": 0.322455,
        "PaymentMethod": 0.303359,
        "PaperlessBilling": 0.191498,
        "Dependents": 0.163870,
        "SeniorCitizen": 0.150453,
        "Partner": 0.150126
    }

    cramers_df = pd.DataFrame(
        list(cramers_v.items()),
        columns=["Variable", "Cramér's V"]
    )

    # Cramér's V horizontal bar chart
    fig, ax = plt.subplots(figsize=(10, 5))

    ax.barh(
        cramers_df["Variable"],
        cramers_df["Cramér's V"]
    )

    ax.set_xlabel("Cramér's V")
    ax.set_ylabel("Customer Attributes")
    ax.set_title("Strength of Association with Customer Churn")

    ax.invert_yaxis()

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    st.write("**Why does this matter?**")

    st.write(
        """
        These findings complement the Chi-square tests by showing
        that statistical significance does not necessarily imply
        a strong association.

        Contract appears particularly important because it
        demonstrated the strongest association with customer churn.
        This supports the patterns observed during exploratory
        data analysis.

        However, association strength alone does not establish
        predictive importance or causation. Further investigation
        through classification modelling will help determine how
        these variables contribute to predicting customer churn.
        """
    )

    # Technical results
    with st.expander("View Technical Results"):

        st.write("**Cramér's V values:**")

        st.dataframe(
            cramers_df,
            hide_index=True,
            use_container_width=True
        )



# Overall Statistical Findings

st.header("Overall Statistical Findings")

with st.container(border=True):

    st.write(
        """
        The statistical analysis identified several customer
        characteristics that are significantly associated with
        customer churn.

        The Chi-square tests revealed statistically significant
        associations between all nine categorical variables and
        customer churn. Contract demonstrated the strongest
        association, as indicated by its Cramér's V value of 0.410116.

        The Mann–Whitney U tests also identified statistically
        significant differences in the distributions of Tenure,
        MonthlyCharges and TotalCharges between customers who
        churned and those who stayed.

        These findings suggest that both categorical and numerical
        customer characteristics are relevant when investigating
        customer churn.
        """
    )

    st.write("**Business Implications**")

    st.write(
        """
        The findings highlight the importance of understanding
        customer contract arrangements, service subscriptions,
        pricing and customer tenure when investigating churn.

        These insights can help guide customer retention strategies
        and identify areas that warrant further investigation.
        """
    )

    st.write("**Transition to Predictive Modelling**")

    st.write(
        """
        Although statistical tests identify significant
        relationships and differences, they do not establish
        causation or determine how accurately customer churn
        can be predicted.

        Therefore, the next stage involves applying machine
        learning classification models to evaluate their ability
        to predict customer churn using the identified customer
        characteristics.
        """
    )
