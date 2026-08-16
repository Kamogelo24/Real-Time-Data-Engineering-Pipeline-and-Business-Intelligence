import json
import os

from kafka import KafkaConsumer
from pymongo import MongoClient
from dotenv import load_dotenv


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")


# ============================================================
# KAFKA CONFIGURATION
# ============================================================

KAFKA_SERVER = "localhost:9092"
TOPIC_NAME = "myStudentGroup"

# Use a new consumer group for the MongoDB version.
# This allows us to test the MongoDB pipeline independently.
CONSUMER_GROUP = "student-group-mongodb-consumer"


# ============================================================
# CHECK MONGODB CONNECTION STRING
# ============================================================

if not MONGO_URI:
    raise ValueError(
        "MONGO_URI was not found. "
        "Make sure your .env file contains MONGO_URI."
    )


# ============================================================
# CONNECT TO MONGODB
# ============================================================

print("Connecting to MongoDB...")

mongo_client = MongoClient(MONGO_URI)

# Test the connection
mongo_client.admin.command("ping")

print("Connected to MongoDB.")
print()


# ============================================================
# SELECT DATABASE AND COLLECTION
# ============================================================

database = mongo_client["CMPG321"]

collection = database["students"]


# ============================================================
# CONNECT TO KAFKA
# ============================================================

print("Connecting to Kafka...")

consumer = KafkaConsumer(
    TOPIC_NAME,

    bootstrap_servers=[KAFKA_SERVER],

    value_deserializer=lambda value: json.loads(
        value.decode("utf-8")
    ),

    auto_offset_reset="earliest",

    enable_auto_commit=False,

    group_id=CONSUMER_GROUP
)

print("Connected to Kafka.")
print()

print("Kafka → MongoDB pipeline is running.")
print("Waiting for student records...")
print("Press CTRL+C to stop.")
print()


# ============================================================
# RECEIVE KAFKA MESSAGES AND INSERT INTO MONGODB
# ============================================================

try:

    for message in consumer:

        student = message.value

        print("========================================")
        print("Student record received from Kafka")
        print("========================================")

        print(f"Student Name:  {student['student_name']}")
        print(f"Group Number:  {student['group_number']}")
        print(f"Member Number: {student['member_number']}")

        # ----------------------------------------------------
        # INSERT INTO MONGODB
        # ----------------------------------------------------

        result = collection.insert_one(student)

        print(f"Inserted into MongoDB.")
        print(f"MongoDB ID: {result.inserted_id}")
        print()

        # ----------------------------------------------------
        # COMMIT KAFKA MESSAGE
        # ----------------------------------------------------

        consumer.commit()

except KeyboardInterrupt:

    print()
    print("Stopping Kafka → MongoDB pipeline...")

finally:

    consumer.close()
    mongo_client.close()

    print("Kafka consumer closed.")
    print("MongoDB connection closed.")