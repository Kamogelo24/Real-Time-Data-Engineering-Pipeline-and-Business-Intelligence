import json
import time
from pathlib import Path

import pandas as pd
from kafka import KafkaProducer


# ============================================================
# CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR /"data"/"cleaned_group_roster_filled_only.xlsx"

KAFKA_SERVER = "localhost:9092"
TOPIC_NAME = "myStudentGroup"


# ============================================================
# LOAD CLEANED EXCEL DATA
# ============================================================

print("Loading cleaned Excel data...")

df = pd.read_excel(DATA_FILE)

print(f"Loaded {len(df)} student records.")
print()


# ============================================================
# CREATE KAFKA PRODUCER
# ============================================================

print("Connecting to Kafka...")

producer = KafkaProducer(
    bootstrap_servers=[KAFKA_SERVER],
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)

print("Connected to Kafka.")
print()


# ============================================================
# SEND EACH STUDENT RECORD TO KAFKA
# ============================================================

for index, row in df.iterrows():

    # Convert the pandas row into a normal Python dictionary
    student = {
        "group_number": (
            int(row["Group #"])
            if pd.notna(row["Group #"])
            else None
        ),

        "member_number": (
            int(row["Member NUMBER"])
            if pd.notna(row["Member NUMBER"])
            else None
        ),

        "student_name": (
            str(row["Student Name"])
            if pd.notna(row["Student Name"])
            else None
        ),

        "group_leader": (
            bool(row["Group Leader"])
            if pd.notna(row["Group Leader"])
            else False
        ),

        "project_group": (
            str(row["Project group"])
            if pd.notna(row["Project group"])
            else None
        ),

        "group_name": (
            str(row["Group Name"])
            if pd.notna(row["Group Name"])
            else None
        )
    }

    # Send the record to Kafka
    producer.send(TOPIC_NAME, value=student)

    print(
        f"Sent record {index + 1}/{len(df)}: "
        f"{student['student_name']} "
        f"(Group {student['group_number']})"
    )

    # Small delay so that you can actually see the streaming
    time.sleep(0.1)


# ============================================================
# MAKE SURE ALL MESSAGES HAVE BEEN SENT
# ============================================================

producer.flush()

print()
print("========================================")
print("All records successfully sent to Kafka.")
print("========================================")

producer.close()