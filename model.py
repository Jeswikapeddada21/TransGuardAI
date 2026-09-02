import pandas as pd
import numpy as np
import os

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib


# ==========================================
# 1. LOAD DATASET
# ==========================================

data_path = "data/transactions.csv"

df = pd.read_csv(data_path)

print("Dataset loaded successfully!")
print("Total records:", len(df))


# ==========================================
# 2. SELECT FEATURES
# ==========================================

features = [
    "amount",
    "transaction_type",
    "location",
    "device_type",
    "merchant_category",
    "hour",
    "transaction_frequency",
    "avg_transaction_amount"
]

X = df[features]
y = df["is_fraud"]


# ==========================================
# 3. DEFINE COLUMNS
# ==========================================

categorical_features = [
    "transaction_type",
    "location",
    "device_type",
    "merchant_category"
]

numerical_features = [
    "amount",
    "hour",
    "transaction_frequency",
    "avg_transaction_amount"
]


# ==========================================
# 4. PREPROCESSING
# ==========================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)


# ==========================================
# 5. RANDOM FOREST MODEL
# ==========================================

random_forest = RandomForestClassifier(
    n_estimators=150,
    random_state=42,
    class_weight="balanced"
)

rf_pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", random_forest)
    ]
)


# ==========================================
# 6. TRAIN / TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ==========================================
# 7. TRAIN RANDOM FOREST
# ==========================================

print("\nTraining Random Forest...")

rf_pipeline.fit(X_train, y_train)

print("Random Forest training completed!")


# ==========================================
# 8. EVALUATE MODEL
# ==========================================

y_pred = rf_pipeline.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)

print("\n========== MODEL PERFORMANCE ==========")
print(f"Accuracy  : {accuracy:.4f}")
print(f"Precision : {precision:.4f}")
print(f"Recall    : {recall:.4f}")
print(f"F1 Score  : {f1:.4f}")


# ==========================================
# 9. ISOLATION FOREST
# ==========================================

print("\nTraining Isolation Forest...")

# Convert categorical features into numerical values
iso_df = pd.get_dummies(
    df[features],
    columns=categorical_features
)

isolation_model = IsolationForest(
    n_estimators=150,
    contamination=0.05,
    random_state=42
)

isolation_model.fit(iso_df)

print("Isolation Forest training completed!")


# ==========================================
# 10. SAVE MODELS
# ==========================================

os.makedirs("models", exist_ok=True)

joblib.dump(
    rf_pipeline,
    "models/random_forest.pkl"
)

joblib.dump(
    isolation_model,
    "models/isolation_forest.pkl"
)

# Save the columns used by Isolation Forest
joblib.dump(
    iso_df.columns.tolist(),
    "models/isolation_features.pkl"
)

print("\nModels saved successfully!")
print("Random Forest  → models/random_forest.pkl")
print("Isolation Forest → models/isolation_forest.pkl")