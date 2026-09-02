# 🛡️ TransGuard AI

## Intelligent Transaction Behavior & Fraud Risk Analysis System

TransGuard AI is a machine learning-based transaction risk analysis system designed to identify suspicious transactions and unusual transaction behavior.

The system combines **Random Forest classification** and **Isolation Forest anomaly detection** to analyze transactions, generate a risk score, classify the transaction risk level, and provide explainable reasons for the detected risk.

## 🚀 Live Demo

https://transguard-ai.streamlit.app

## 📂 GitHub Repository

https://github.com/Jeswikapeddada21/TransGuardAI

## ✨ Features

- 🔍 Transaction behavior analysis
- 🤖 Fraud detection using Random Forest
- 🚨 Anomaly detection using Isolation Forest
- 📊 Risk score generation from 0–100
- 🟢 LOW, 🟡 MEDIUM, 🟠 HIGH and 🔴 CRITICAL risk levels
- 💡 Explainable risk factors
- 📈 Interactive transaction analytics
- 🗄️ Cloud MySQL-compatible database integration
- 📜 Transaction history tracking
- 🌐 Streamlit cloud deployment

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Random Forest | Fraud classification |
| Isolation Forest | Anomaly detection |
| Streamlit | Web application and dashboard |
| Plotly | Data visualization |
| MySQL / TiDB Cloud | Transaction storage |
| Git & GitHub | Version control and project hosting |

## 🧠 Machine Learning Models

### Random Forest

Random Forest is used to classify transactions as potentially fraudulent or genuine based on transaction characteristics.

### Isolation Forest

Isolation Forest identifies unusual transaction behavior and detects potential anomalies.

### Risk Engine

The risk engine combines machine learning predictions with behavioral factors such as:

- Transaction amount compared with average amount
- New device usage
- Unusual transaction time
- High transaction frequency
- ML fraud probability
- Anomaly detection result

The combined signals generate a final risk score.

## 🔄 System Workflow

```text
Transaction Input
       ↓
Data Preprocessing
       ↓
Random Forest
       ↓
Fraud Probability
       ↓
Isolation Forest
       ↓
Anomaly Detection
       ↓
Behavior Analysis
       ↓
Risk Engine
       ↓
Risk Score & Risk Level
       ↓
Transaction History
       ↓
Cloud Database
