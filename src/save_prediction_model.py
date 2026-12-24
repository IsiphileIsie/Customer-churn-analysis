
from pathlib import Path
import joblib
from sklearn.linear_model import LogisticRegression

from src.database import load_customer_data
from src.data_cleaning import clean_customer_data
from src.preprocessing import (
    separate_features_target,
    identify_feature_types,
    split_data,
    create_preprocessor,
    preprocess_data
)

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"


def main():
    # Load and clean customer data
    df = load_customer_data()
    df = clean_customer_data(df)

    # Separate features and target
    X, y = separate_features_target(df)

    # Identify numerical and categorical features
    numerical_features, categorical_features = identify_feature_types(X)

    # Split the data using the notebook configuration
    X_train, X_test, y_train, y_test = split_data(X, y)

    # Create and fit the preprocessor
    preprocessor = create_preprocessor(
        numerical_features,
        categorical_features
    )

    X_train_processed, X_test_processed = preprocess_data(
        preprocessor,
        X_train,
        X_test
    )

    # Train the Balanced Logistic Regression model
    model = LogisticRegression(
        class_weight="balanced",
        random_state=42
    )

    model.fit(X_train_processed, y_train)

    # Save the fitted preprocessor and model
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        preprocessor,
        MODEL_DIR / "churn_preprocessor.joblib"
    )

    joblib.dump(
        model,
        MODEL_DIR / "balanced_logistic_regression.joblib"
    )

    print("Model and preprocessor saved successfully.")
    print(f"Training records: {len(X_train)}")
    print(f"Testing records: {len(X_test)}")
    print(f"Numerical features: {len(numerical_features)}")
    print(f"Categorical features: {len(categorical_features)}")


if __name__ == "__main__":
    main()
