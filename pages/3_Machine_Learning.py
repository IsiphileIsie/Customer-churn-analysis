import streamlit as st
import pandas as pd
from src.database import load_customer_data

st.title("Machine Learning")
st.write(
    "Explore the machine learning models developed to predict customer churn "
    "and evaluate their performance."
)

st.subheader("Model Performance Comparison")

model_comparison = pd.DataFrame({
    "Model": [
        "Logistic Regression",
        "Balanced Logistic Regression",
        "Logistic Regression (0.4)",
        "Logistic Regression (0.35)",
        "Logistic Regression (0.3)",
        "Random Forest",
        "Gradient Boosting"
    ],
    "Accuracy": [
        0.8055, 0.7381, 0.7771, 0.7644, 0.7495, 0.7700, 0.8027
    ],
    "Precision": [
        0.6572, 0.5043, 0.5682, 0.5432, 0.5193, 0.5592, 0.6655
    ],
    "Recall": [
        0.5588, 0.7834, 0.6684, 0.7059, 0.7540, 0.6310, 0.5160
    ],
    "F1-score": [
        0.6040, 0.6136, 0.6143, 0.6140, 0.6150, 0.5930, 0.5813
    ],
    "ROC-AUC": [
        0.8421, 0.8416, 0.8421, 0.8421, 0.8421, 0.8213, 0.8434
    ]
})

st.dataframe(
    model_comparison.style.format({
        "Accuracy": "{:.2%}",
        "Precision": "{:.2%}",
        "Recall": "{:.2%}",
        "F1-score": "{:.2%}",
        "ROC-AUC": "{:.2%}"
    }),
    use_container_width=True,
    hide_index=True
)

st.subheader("Model Performance Visualisation")

chart_data = model_comparison.set_index("Model")[
    ["Precision", "Recall", "F1-score"]
]

st.bar_chart(
    chart_data,
    y_label="Score",
    x_label="Model"
)

st.divider()

st.subheader("Key Model Findings")

st.markdown("""
- **Highest Accuracy:** Logistic Regression (80.55%).
- **Highest Precision:** Gradient Boosting (66.55%).
- **Highest Recall:** Balanced Logistic Regression (78.34%).
- **Highest F1-score:** Logistic Regression with threshold 0.3 (61.50%).
- **Highest ROC-AUC:** Gradient Boosting (84.34%).

These results demonstrate that model selection depends on the
business objective. Since identifying customers at risk of churn
is important, Recall and F1-score are particularly relevant.
""")

st.divider()

st.subheader("Logistic Regression: Feature Importance")

st.write(
    "The coefficients below show how different customer "
    "attributes influence the Logistic Regression model's "
    "predicted log-odds of churn."
)

coefficient_data = pd.DataFrame({
    "Feature": [
        "Tenure",
        "Two-year contract",
        "Fiber optic",
        "Monthly charges",
        "Month-to-month contract",
        "DSL",
        "Total charges"
    ],
    "Coefficient": [
        -1.1544,
        -0.7755,
        0.7080,
        -0.6761,
        0.6577,
        -0.6225,
        0.4897
    ]
})

st.dataframe(
    coefficient_data,
    use_container_width=True,
    hide_index=True
)

st.markdown("""
**Interpretation:**

- Negative coefficients indicate a lower predicted likelihood of churn.
- Positive coefficients indicate a higher predicted likelihood of churn.
- Tenure has the largest absolute coefficient, suggesting an
  important relationship with the model's churn predictions.
- Month-to-month contracts have a positive coefficient, while
  two-year contracts have a negative coefficient.

These are modelled relationships, not evidence of causation.
""")

st.subheader("Visualising Logistic Regression Coefficients")

chart_data = coefficient_data.set_index("Feature")

st.bar_chart(
    chart_data,
    horizontal=True,
    x_label="Coefficient Value"
)

st.divider()

st.subheader("SHAP Model Interpretability")

st.write("""
SHAP (SHapley Additive exPlanations) helps explain how
individual customer attributes contribute to the model's
churn predictions.

Unlike Logistic Regression coefficients, SHAP values show
how features influence individual predictions.
""")

st.info("""
Positive SHAP values push a prediction towards customer churn,
while negative SHAP values push a prediction towards customer retention.
""")

st.subheader("SHAP Feature Importance")

shap_data = pd.DataFrame({
    "Feature": [
        "Tenure",
        "Monthly Charges",
        "Total Charges",
        "Fiber optic",
        "Month-to-month contract",
        "Two-year contract",
        "DSL",
        "Streaming Movies",
        "Paperless Billing",
        "Streaming TV"
    ],
    "Mean Absolute SHAP": [
        1.032586,
        0.578284,
        0.402260,
        0.353990,
        0.327578,
        0.262009,
        0.258630,
        0.133580,
        0.129430,
        0.120394
    ]
})

st.bar_chart(
    shap_data.set_index("Feature"),
    horizontal=True,
    x_label="Mean Absolute SHAP Value"
)

st.caption(
    "Higher values indicate a greater overall contribution "
    "to the model's predictions."
)

st.divider()
st.subheader("Final Model Selection")

st.markdown("""
Based on the evaluation results, **Balanced Logistic Regression**
was selected as the preferred model because its primary objective
is to identify as many customers at risk of churning as possible.

It achieved the highest Recall of **78.34%** among the evaluated
models, meaning it identified a larger proportion of actual
churners.

However, its Precision of **50.43%** indicates that some customers
flagged as likely to churn may actually stay.

For a telecommunications company, this trade-off may be acceptable
because identifying at-risk customers creates opportunities for
targeted retention strategies.
""")

st.divider()
st.subheader("Project Conclusion")

st.markdown("""
This project combined exploratory data analysis, statistical
testing, and machine learning to investigate and predict
customer churn.

The analysis identified several important patterns:
- Customers with shorter tenure showed higher churn rates.
- Month-to-month contracts were associated with higher churn.
- Monthly charges and internet service were also important
  factors associated with customer churn.
- Statistical tests confirmed significant relationships
  between several customer attributes and churn.

Multiple machine learning models were evaluated.
Balanced Logistic Regression was selected as the preferred
model because it achieved the highest Recall of 78.34%.

These findings can help a telecommunications company identify
customers at risk of leaving and develop targeted retention
strategies.
""")

st.subheader("Project Limitations")

st.markdown("""
Despite the useful findings, the analysis has some limitations:

- **Class imbalance:** The dataset contains fewer customers
  who churned than customers who stayed.
- **False positives:** Balanced Logistic Regression has
  relatively low Precision, meaning some customers identified
  as at risk may not actually churn.
- **Limited features:** The dataset does not include factors
  such as customer satisfaction, complaints, or competitor
  activity.
- **No causal conclusions:** Statistical associations and
  model relationships do not establish that a particular
  customer attribute causes churn.
""")