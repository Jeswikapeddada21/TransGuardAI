import os
import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host=os.environ.get("TIDB_HOST"),
        port=int(os.environ.get("TIDB_PORT", "4000")),
        user=os.environ.get("TIDB_USER"),
        password=os.environ.get("TIDB_PASSWORD"),
        database=os.environ.get("TIDB_DATABASE", "test"),
        ssl_ca=os.environ.get("TIDB_CA", "isrgrootx1.pem"),
        ssl_verify_cert=True,
        ssl_verify_identity=True,
        use_pure=True
    )


def save_transaction(transaction, result):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO transaction_analysis (
        transaction_id,
        user_id,
        amount,
        transaction_type,
        location,
        device_type,
        merchant_category,
        transaction_hour,
        transaction_frequency,
        avg_transaction_amount,
        fraud_probability,
        anomaly_status,
        risk_score,
        risk_level,
        prediction,
        reasons
    )
    VALUES (
        %s, %s, %s, %s, %s, %s, %s, %s,
        %s, %s, %s, %s, %s, %s, %s, %s
    )
    """

    reasons_text = "; ".join(result["reasons"])

    values = (
        transaction.get("transaction_id", "LIVE-TXN"),
        transaction.get("user_id", "LIVE-USER"),
        transaction["amount"],
        transaction["transaction_type"],
        transaction["location"],
        transaction["device_type"],
        transaction["merchant_category"],
        transaction["hour"],
        transaction["transaction_frequency"],
        transaction["avg_transaction_amount"],
        result["fraud_probability"],
        result["anomaly"],
        result["risk_score"],
        result["risk_level"],
        result["prediction"],
        reasons_text
    )

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_transaction_history():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM transaction_analysis
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return data