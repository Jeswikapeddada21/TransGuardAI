import streamlit as st
import pandas as pd
import plotly.express as px

from risk_engine import analyze_transaction
from database import save_transaction, get_transaction_history


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="TransGuard AI",
    page_icon="🛡️",
    layout="wide"
)


# =========================================================
# PREMIUM UI STYLING
# =========================================================

st.markdown("""
<style>

/* ---------- SIDEBAR ---------- */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b1324 0%, #111c30 100%);
    border-right: 1px solid #26344d;
}

section[data-testid="stSidebar"] > div {
    padding: 2rem 1.2rem 1.5rem 1.2rem;
}

.sidebar-title {
    font-size: 31px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 12px;
}

.sidebar-subtitle {
    font-size: 16px;
    color: #b7c3d6;
    line-height: 1.65;
    margin-bottom: 30px;
}

.sidebar-section {
    color: #ffffff;
    font-size: 21px;
    font-weight: 750;
    margin-top: 24px;
    margin-bottom: 16px;
}

div[role="radiogroup"] label {
    background: transparent;
    border-radius: 10px;
    padding: 13px 12px;
    margin: 4px 0;
}

div[role="radiogroup"] label p {
    color: #eef3fa;
    font-size: 17px;
    font-weight: 650;
}

/* ---------- AI CARDS ---------- */

.ai-card {
    background: linear-gradient(135deg, #162238, #101a2c);
    border: 1px solid #2b3a52;
    border-left: 4px solid #22c55e;
    border-radius: 12px;
    padding: 16px;
    margin: 11px 0;
}

.ai-title {
    color: #ffffff;
    font-size: 17px;
    font-weight: 750;
    margin-bottom: 8px;
}

.ai-text {
    color: #b3bfd0;
    font-size: 13px;
    line-height: 1.6;
}

.active-badge {
    background: #16a34a;
    color: white;
    font-size: 10px;
    font-weight: 800;
    padding: 4px 8px;
    border-radius: 10px;
    float: right;
}

.system-status {
    background: rgba(22, 163, 74, 0.15);
    border: 1px solid #166534;
    border-radius: 12px;
    padding: 16px;
    margin-top: 20px;
}

.system-title {
    color: #4ade80;
    font-size: 15px;
    font-weight: 750;
}

.system-text {
    color: #b3bfd0;
    font-size: 12px;
    margin-top: 6px;
}

/* ---------- MAIN AREA ---------- */

.main-title {
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 5px;
}

.hero-text {
    font-size: 17px;
    color: #b7c3d6;
    line-height: 1.6;
}

/* ---------- RESULT CARDS ---------- */

.result-card {
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #2b3a52;
    background: #101a2c;
    margin-bottom: 12px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_data():
    return pd.read_csv("data/transactions.csv")


df = load_data()


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(
    '<div class="sidebar-title">🛡️ TransGuard AI</div>',
    unsafe_allow_html=True
)

st.sidebar.markdown(
    '<div class="sidebar-subtitle">'
    'Intelligent Transaction Behavior & Fraud Risk Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    '<div class="sidebar-section">🧭 Navigation</div>',
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "🔎 Analyze Transaction",
        "📜 Transaction History",
        "📊 Risk Analytics"
    ],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    '<div class="sidebar-section">🤖 AI Risk Monitoring</div>',
    unsafe_allow_html=True
)

st.sidebar.markdown(
    """
    <div class="ai-card">
        <div class="ai-title">
            🤖 Random Forest
            <span class="active-badge">ACTIVE</span>
        </div>
        <div class="ai-text">
            Classifies transactions as genuine or suspicious using
            learned transaction patterns.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown(
    """
    <div class="ai-card">
        <div class="ai-title">
            🔍 Isolation Forest
            <span class="active-badge">ACTIVE</span>
        </div>
        <div class="ai-text">
            Detects unusual transaction behavior and identifies
            potential anomalies.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown(
    """
    <div class="ai-card">
        <div class="ai-title">
            🗄️ MySQL Database
            <span class="active-badge">ACTIVE</span>
        </div>
        <div class="ai-text">
            Stores analyzed transactions, risk scores, and fraud
            analysis history.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown(
    """
    <div class="system-status">
        <div class="system-title">🛡️ System Active & Protected</div>
        <div class="system-text">
            Real-time fraud risk analysis in progress
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# DASHBOARD
# =========================================================

if page == "🏠 Dashboard":

    st.title("🛡️ TransGuard AI")

    st.subheader(
        "Intelligent Transaction Behavior & Fraud Risk Analysis System"
    )

    st.write(
        "Analyze transaction behavior, detect suspicious activities, "
        "and assess fraud risk using machine learning and anomaly detection."
    )

    # ---------- KEY METRICS ----------

    total_transactions = len(df)
    fraud_transactions = int(df["is_fraud"].sum())
    genuine_transactions = total_transactions - fraud_transactions
    total_amount = df["amount"].sum()

    fraud_rate = (fraud_transactions / total_transactions) * 100
    avg_transaction = df["amount"].mean()

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Transactions", f"{total_transactions:,}")
    col2.metric("Fraud Transactions", f"{fraud_transactions:,}")
    col3.metric("Genuine Transactions", f"{genuine_transactions:,}")
    col4.metric("Fraud Rate", f"{fraud_rate:.1f}%")
    col5.metric("Avg. Transaction", f"₹{avg_transaction:,.0f}")

    st.divider()

    # ---------- CHARTS ----------

    col1, col2 = st.columns(2)

    with col1:

        chart_data = pd.DataFrame({
            "Type": ["Genuine", "Fraud"],
            "Count": [genuine_transactions, fraud_transactions]
        })

        fig_distribution = px.pie(
            chart_data,
            names="Type",
            values="Count",
            title="Transaction Distribution",
            hole=0.45
        )

        st.plotly_chart(
            fig_distribution,
            width="stretch"
        )

    with col2:

        location_data = (
            df[df["is_fraud"] == 1]
            .groupby("location")
            .size()
            .reset_index(name="Fraud Count")
            .sort_values("Fraud Count", ascending=False)
        )

        fig_location = px.bar(
            location_data,
            x="location",
            y="Fraud Count",
            title="Fraud Transactions by Location",
            labels={
                "location": "Location",
                "Fraud Count": "Fraud Count"
            }
        )

        st.plotly_chart(
            fig_location,
            width="stretch"
        )

    st.divider()

    # ---------- TRANSACTION AMOUNT BY TYPE ----------

    type_data = (
        df.groupby("transaction_type")["amount"]
        .sum()
        .reset_index()
    )

    fig_type = px.bar(
        type_data,
        x="transaction_type",
        y="amount",
        title="Transaction Amount by Transaction Type",
        labels={
            "transaction_type": "Transaction Type",
            "amount": "Total Amount"
        }
    )

    st.plotly_chart(
        fig_type,
        width="stretch"
    )

    st.divider()

    # ---------- AI RISK MONITORING ----------

    st.subheader("🔍 AI Risk Monitoring")

    status_col1, status_col2, status_col3 = st.columns(3)

    with status_col1:
        st.success(
            "🤖 Random Forest Active\n\n"
            "Classifies transactions as genuine or suspicious "
            "based on learned transaction patterns."
        )

    with status_col2:
        st.success(
            "🔍 Isolation Forest Active\n\n"
            "Detects unusual transaction behavior and identifies "
            "potential anomalies."
        )

    with status_col3:
        st.success(
            "🗄️ MySQL Connected\n\n"
            "Stores analyzed transactions, risk scores, and "
            "fraud analysis history."
        )


# =========================================================
# ANALYZE TRANSACTION
# =========================================================

elif page == "🔎 Analyze Transaction":

    st.title("🔎 Analyze New Transaction")

    st.write(
        "Enter transaction details to calculate fraud risk."
    )

    col1, col2 = st.columns(2)

    with col1:

        amount = st.number_input(
            "Transaction Amount (₹)",
            min_value=100.0,
            max_value=500000.0,
            value=2000.0,
            step=100.0
        )

        transaction_type = st.selectbox(
            "Transaction Type",
            ["Online", "POS", "ATM"]
        )

        location = st.selectbox(
            "Location",
            [
                "Eluru",
                "Vijayawada",
                "Hyderabad",
                "Bangalore",
                "Chennai",
                "Mumbai",
                "Delhi"
            ]
        )

        device_type = st.selectbox(
            "Device",
            ["Known", "New"]
        )

    with col2:

        merchant_category = st.selectbox(
            "Merchant Category",
            [
                "Groceries",
                "Electronics",
                "Travel",
                "Food",
                "Clothing",
                "Utilities"
            ]
        )

        hour = st.slider(
            "Transaction Hour",
            0,
            23,
            14
        )

        transaction_frequency = st.slider(
            "Transaction Frequency",
            1,
            15,
            3
        )

        avg_transaction_amount = st.number_input(
            "User's Average Transaction Amount (₹)",
            min_value=100.0,
            max_value=100000.0,
            value=3000.0,
            step=100.0
        )

    st.divider()

    if st.button(
        "🔎 ANALYZE TRANSACTION",
        width="stretch"
    ):

        transaction = {
            "amount": amount,
            "transaction_type": transaction_type,
            "location": location,
            "device_type": device_type,
            "merchant_category": merchant_category,
            "hour": hour,
            "transaction_frequency": transaction_frequency,
            "avg_transaction_amount": avg_transaction_amount
        }

        result = analyze_transaction(transaction)

        try:
            save_transaction(transaction, result)
            st.success(
                "Transaction saved to MySQL successfully!"
            )
        except Exception as e:
            st.warning(
                f"MySQL save failed: {e}"
            )

        st.subheader("Risk Analysis Result")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Risk Score",
            f"{result['risk_score']}/100"
        )

        col2.metric(
            "Risk Level",
            result["risk_level"]
        )

        col3.metric(
            "Prediction",
            result["prediction"]
        )

        st.write(
            f"**Fraud Probability:** "
            f"{result['fraud_probability']}%"
        )

        st.write(
            f"**Anomaly Status:** "
            f"{result['anomaly']}"
        )

        st.subheader(
            "Why was this transaction flagged?"
        )

        if result["reasons"]:

            for reason in result["reasons"]:
                st.warning(
                    f"⚠️ {reason}"
                )

        else:

            st.success(
                "No significant risk factors detected."
            )


# =========================================================
# TRANSACTION HISTORY
# =========================================================

elif page == "📜 Transaction History":

    st.title("📜 Transaction History")

    st.write(
        "Transactions analyzed and saved in the system."
    )

    try:

        history = get_transaction_history()

        if history:

            history_df = pd.DataFrame(history)

            st.success(
                f"{len(history_df)} transaction(s) found in MySQL."
            )

            display_columns = [
                "id",
                "transaction_id",
                "amount",
                "transaction_type",
                "location",
                "device_type",
                "risk_score",
                "risk_level",
                "prediction",
                "created_at"
            ]

            display_df = history_df[display_columns]

            st.dataframe(
                display_df,
                width="stretch",
                height=400
            )

        else:

            st.info(
                "No analyzed transactions found in MySQL."
            )

    except Exception as e:

        st.error(
            f"Unable to load transaction history: {e}"
        )


# =========================================================
# RISK ANALYTICS
# =========================================================

elif page == "📊 Risk Analytics":

    st.title("📊 Risk Analytics")

    st.write(
        "Explore fraud patterns, transaction behavior, "
        "and transaction amount distribution."
    )

    col1, col2 = st.columns(2)

    # ---------- FRAUD BY LOCATION ----------

    with col1:

        fraud_by_location = (
            df.groupby("location")["is_fraud"]
            .sum()
            .reset_index()
            .rename(
                columns={
                    "location": "Location",
                    "is_fraud": "Fraud Count"
                }
            )
        )

        fig1 = px.bar(
            fraud_by_location,
            x="Location",
            y="Fraud Count",
            title="Fraud Transactions by Location"
        )

        st.plotly_chart(
            fig1,
            width="stretch"
        )

    # ---------- AMOUNT BY TYPE ----------

    with col2:

        amount_by_type = (
            df.groupby("transaction_type")["amount"]
            .sum()
            .reset_index()
            .rename(
                columns={
                    "transaction_type": "Transaction Type",
                    "amount": "Total Amount"
                }
            )
        )

        fig2 = px.bar(
            amount_by_type,
            x="Transaction Type",
            y="Total Amount",
            title="Transaction Amount by Type"
        )

        st.plotly_chart(
            fig2,
            width="stretch"
        )

    st.divider()

    # ---------- AMOUNT DISTRIBUTION ----------

    st.subheader(
        "💰 Transaction Amount Distribution"
    )

    fig3 = px.histogram(
        df,
        x="amount",
        color="transaction_type",
        title="Transaction Amount Distribution",
        labels={
            "amount": "Transaction Amount (₹)",
            "transaction_type": "Transaction Type"
        }
    )

    st.plotly_chart(
        fig3,
        width="stretch"
    )
