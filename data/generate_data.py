import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

# Number of transactions
n = 5000

transaction_types = ["Online", "POS", "ATM"]
locations = ["Eluru", "Vijayawada", "Hyderabad", "Bangalore", "Chennai", "Mumbai", "Delhi"]
devices = ["Known", "New"]
merchant_categories = [
    "Groceries",
    "Electronics",
    "Travel",
    "Food",
    "Clothing",
    "Utilities"
]

data = []

for i in range(1, n + 1):

    user_id = random.randint(1, 100)

    # Normal transaction amount
    amount = round(np.random.lognormal(mean=7.5, sigma=0.8), 2)
    amount = min(max(amount, 100), 20000)

    transaction_type = random.choice(transaction_types)
    location = random.choice(locations)
    device_type = random.choices(
        devices,
        weights=[90, 10]
    )[0]

    merchant_category = random.choice(merchant_categories)

    # Normal transaction time
    hour = random.randint(7, 22)

    transaction_frequency = random.randint(1, 10)

    avg_transaction_amount = round(
        np.random.uniform(500, 7000), 2
    )

    # Fraud conditions
    fraud_score = 0

    if amount > 15000:
        fraud_score += 1

    if device_type == "New":
        fraud_score += 1

    if hour <= 4 or hour >= 23:
        fraud_score += 1

    if transaction_frequency >= 9:
        fraud_score += 1

    if amount > avg_transaction_amount * 3:
        fraud_score += 1

    # Small random fraud probability
    if random.random() < 0.03:
        fraud_score += 1

    is_fraud = 1 if fraud_score >= 2 else 0

    data.append([
        f"TXN{i:05d}",
        f"USER{user_id:03d}",
        amount,
        transaction_type,
        location,
        device_type,
        merchant_category,
        hour,
        transaction_frequency,
        avg_transaction_amount,
        is_fraud
    ])

columns = [
    "transaction_id",
    "user_id",
    "amount",
    "transaction_type",
    "location",
    "device_type",
    "merchant_category",
    "hour",
    "transaction_frequency",
    "avg_transaction_amount",
    "is_fraud"
]

df = pd.DataFrame(data, columns=columns)

# Save dataset
df.to_csv("transactions.csv", index=False)

print("Dataset generated successfully!")
print(f"Total transactions: {len(df)}")
print(f"Fraud transactions: {df['is_fraud'].sum()}")
print(f"Genuine transactions: {(df['is_fraud'] == 0).sum()}")
print("\nFirst 5 transactions:")
print(df.head())