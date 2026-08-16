import json
import os
from pathlib import Path

from dotenv import load_dotenv
from kafka import KafkaConsumer
from pymongo import MongoClient


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

MONGO_URI = os.getenv("MONGO_URI")


if not MONGO_URI:

    raise ValueError(
        "MONGO_URI was not found. "
        "Make sure your .env file contains MONGO_URI."
    )


# ============================================================
# KAFKA CONFIGURATION
# ============================================================

KAFKA_SERVER = "localhost:9092"
TOPIC_NAME = "clearvuePayments"

CONSUMER_GROUP = "clearvue-payments-mongodb"


# ============================================================
# MONGODB CONFIGURATION
# ============================================================

DATABASE_NAME = "ClearVue"

COLLECTION_NAME = "payments"


# ============================================================
# CONNECT TO MONGODB
# ============================================================

print("Connecting to MongoDB...")

mongo_client = MongoClient(MONGO_URI)

# Test connection
mongo_client.admin.command("ping")

print("Connected to MongoDB.")
print()


database = mongo_client[DATABASE_NAME]

collection = database[COLLECTION_NAME]


# ============================================================
# CONNECT TO KAFKA
# ============================================================

print("Connecting to Kafka...")

consumer = KafkaConsumer(

    TOPIC_NAME,

    bootstrap_servers=[KAFKA_SERVER],

    group_id=CONSUMER_GROUP,

    auto_offset_reset="earliest",

    enable_auto_commit=False,

    value_deserializer=lambda value:
        json.loads(value.decode("utf-8"))
)


print("Connected to Kafka.")
print()

print("==============================================")
print("CLEARVUE KAFKA → MONGODB PAYMENT PIPELINE")
print("==============================================")

print("Waiting for payment transactions...")
print("Press CTRL+C to stop.")
print()


# ============================================================
# RECEIVE PAYMENTS
# ============================================================

try:

    for message in consumer:

        payment = message.value

        print("----------------------------------------------")
        print("Payment received from Kafka")
        print("----------------------------------------------")

        print(
            f"Customer Number: "
            f"{payment.get('customer_number')}"
        )

        print(
            f"Deposit Ref: "
            f"{payment.get('deposit_ref')}"
        )

        print(
            f"Deposit Date: "
            f"{payment.get('deposit_date')}"
        )

        print(
            f"Total Payment: "
            f"{payment.get('tot_payment')}"
        )


        # ----------------------------------------------------
        # INSERT INTO MONGODB
        # ----------------------------------------------------

        result = collection.insert_one(payment)


        print()
        print("✓ Payment inserted into MongoDB.")

        print(
            f"MongoDB ID: {result.inserted_id}"
        )


        # ----------------------------------------------------
        # COMMIT KAFKA MESSAGE
        # ----------------------------------------------------

        consumer.commit()

        print("✓ Kafka message committed.")
        print()


except KeyboardInterrupt:

    print()
    print("Stopping payment consumer...")


finally:

    consumer.close()

    mongo_client.close()

    print("Kafka consumer closed.")
    print("MongoDB connection closed.")