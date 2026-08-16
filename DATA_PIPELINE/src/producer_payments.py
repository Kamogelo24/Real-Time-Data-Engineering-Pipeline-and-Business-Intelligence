import json
import time
from pathlib import Path

import pandas as pd
from kafka import KafkaProducer


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

PAYMENT_FILE = (
    BASE_DIR
    / "data"
    / "cleaned"
    / "Payment Lines_cleaned.xlsx"
)


# ============================================================
# KAFKA CONFIGURATION
# ============================================================

KAFKA_SERVER = "localhost:9092"
TOPIC_NAME = "clearvuePayments"


# ============================================================
# LOAD PAYMENT DATA
# ============================================================

print("Loading payment data...")

df = pd.read_excel(
    PAYMENT_FILE,
    engine="openpyxl"
)

print(f"Loaded {len(df)} payment records.")
print()


# ============================================================
# CLEAN VALUES FOR JSON
# ============================================================

# Convert dates to strings because JSON cannot directly
# serialize pandas Timestamp objects.

if "deposit_date" in df.columns:
    df["deposit_date"] = df["deposit_date"].astype(str)


# Replace pandas NaN values with None
df = df.where(pd.notnull(df), None)


# ============================================================
# CREATE KAFKA PRODUCER
# ============================================================

print("Connecting to Kafka...")

producer = KafkaProducer(
    bootstrap_servers=[KAFKA_SERVER],

    value_serializer=lambda value: json.dumps(
        value
    ).encode("utf-8"),

    key_serializer=lambda key: key.encode("utf-8")
)

print("Connected to Kafka.")
print()


# ============================================================
# SEND PAYMENT RECORDS
# ============================================================

try:

    for index, row in df.iterrows():

        payment = row.to_dict()

        # Convert the record number into a string.
        # This gives every Excel row a stable key.
        record_key = f"payment-{index + 1}"

        producer.send(
            TOPIC_NAME,
            key=record_key,
            value=payment
        )

        producer.flush()

        print("----------------------------------------")
        print(f"Payment {index + 1}/{len(df)}")
        print("----------------------------------------")

        print(f"Customer Number: {payment.get('customer_number')}")
        print(f"Financial Period: {payment.get('fin_period')}")
        print(f"Deposit Date:     {payment.get('deposit_date')}")
        print(f"Deposit Ref:      {payment.get('deposit_ref')}")
        print(f"Bank Amount:      {payment.get('bank_amt')}")
        print(f"Discount:         {payment.get('discount')}")
        print(f"Total Payment:    {payment.get('tot_payment')}")
        print()

        # ----------------------------------------------------
        # SIMULATE REAL-TIME STREAMING
        # ----------------------------------------------------
        # Wait two seconds before sending the next transaction.

        time.sleep(2)


except KeyboardInterrupt:

    print()
    print("Payment producer stopped by user.")


finally:

    producer.flush()
    producer.close()

    print("Kafka producer closed.")