import pandas as pd
import numpy as np
import joblib


# Load trained models
rf_model = joblib.load("models/random_forest.pkl")
isolation_model = joblib.load("models/isolation_forest.pkl")
isolation_features = joblib.load("models/isolation_features.pkl")


def analyze_transaction(transaction):
    """
    Analyze a single transaction and return
    fraud prediction, anomaly result, risk score,
    risk level and reasons.
    """

    # Convert input into DataFrame
    df = pd.DataFrame([transaction])

    # -----------------------------------------
    # 1. Random Forest Prediction
    # -----------------------------------------

    prediction = rf_model.predict(df)[0]

    probability = rf_model.predict_proba(df)[0][1]

    # -----------------------------------------
    # 2. Isolation Forest
    # -----------------------------------------

    categorical_features = [
        "transaction_type",
        "location",
        "device_type",
        "merchant_category"
    ]

    iso_df = pd.get_dummies(
        df,
        columns=categorical_features
    )

    # Make sure same columns as training
    iso_df = iso_df.reindex(
        columns=isolation_features,
        fill_value=0
    )

    anomaly_prediction = isolation_model.predict(iso_df)[0]

    is_anomaly = anomaly_prediction == -1

    # -----------------------------------------
    # 3. Behavioral Analysis
    # -----------------------------------------

    amount = float(transaction["amount"])
    average_amount = float(
        transaction["avg_transaction_amount"]
    )

    hour = int(transaction["hour"])
    frequency = int(
        transaction["transaction_frequency"]
    )

    device = transaction["device_type"]

    reasons = []
    risk_score = 0

    # -----------------------------------------
    # 4. Fraud Model Contribution
    # -----------------------------------------

    if prediction == 1:
        risk_score += 40
        reasons.append(
            "Machine learning model identified the transaction as suspicious"
        )
    else:
        risk_score += int(probability * 20)

    # -----------------------------------------
    # 5. Anomaly Contribution
    # -----------------------------------------

    if is_anomaly:
        risk_score += 20
        reasons.append(
            "Transaction behavior appears unusual"
        )

    # -----------------------------------------
    # 6. Amount Analysis
    # -----------------------------------------

    if amount > average_amount * 3:
        risk_score += 15
        reasons.append(
            "Transaction amount is significantly higher than the user's normal average"
        )

    elif amount > average_amount * 2:
        risk_score += 8
        reasons.append(
            "Transaction amount is higher than the user's normal average"
        )

    # -----------------------------------------
    # 7. Device Analysis
    # -----------------------------------------

    if device == "New":
        risk_score += 10
        reasons.append(
            "Transaction is coming from a new device"
        )

    # -----------------------------------------
    # 8. Time Analysis
    # -----------------------------------------

    if hour <= 4 or hour >= 23:
        risk_score += 10
        reasons.append(
            "Transaction occurred at an unusual time"
        )

    # -----------------------------------------
    # 9. Frequency Analysis
    # -----------------------------------------

    if frequency >= 9:
        risk_score += 5
        reasons.append(
            "High transaction frequency detected"
        )

    # -----------------------------------------
    # 10. Limit Score
    # -----------------------------------------

    risk_score = min(risk_score, 100)

    # -----------------------------------------
    # 11. Risk Level
    # -----------------------------------------

    if risk_score <= 30:
        risk_level = "LOW"

    elif risk_score <= 60:
        risk_level = "MEDIUM"

    elif risk_score <= 80:
        risk_level = "HIGH"

    else:
        risk_level = "CRITICAL"

    # -----------------------------------------
    # 12. Final Prediction
    # -----------------------------------------

    if risk_score >= 61:
        final_prediction = "SUSPICIOUS"
    else:
        final_prediction = "GENUINE"

    return {
        "prediction": final_prediction,
        "fraud_probability": round(
            probability * 100, 2
        ),
        "anomaly": "ANOMALY" if is_anomaly else "NORMAL",
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons
    }