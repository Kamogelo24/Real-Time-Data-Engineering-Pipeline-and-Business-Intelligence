import json
from kafka import KafkaConsumer


# ============================================================
# CONFIGURATION
# ============================================================

KAFKA_SERVER = "localhost:9092"
TOPIC_NAME = "myStudentGroup"


# ============================================================
# CREATE KAFKA CONSUMER
# ============================================================

print("Connecting to Kafka...")

consumer = KafkaConsumer(
    TOPIC_NAME,

    bootstrap_servers=[KAFKA_SERVER],

    # Convert JSON bytes back into a Python dictionary
    value_deserializer=lambda value: json.loads(
        value.decode("utf-8")
    ),

    # Start from the earliest available message
    # when this consumer group has no previous offset.
    auto_offset_reset="earliest",

    # Prevent Kafka from automatically committing offsets.
    enable_auto_commit=False,

    # Give this consumer its own group
    group_id="student-group-consumer"
)

print("Connected to Kafka.")
print()
print("Waiting for student records...")
print("Press CTRL+C to stop.")
print()


# ============================================================
# RECEIVE MESSAGES
# ============================================================

try:

    for message in consumer:

        student = message.value

        print("========================================")
        print("New student record received")
        print("========================================")

        print(f"Group Number:   {student['group_number']}")
        print(f"Member Number:  {student['member_number']}")
        print(f"Student Name:   {student['student_name']}")
        print(f"Group Leader:   {student['group_leader']}")
        print(f"Project Group:  {student['project_group']}")
        print(f"Group Name:     {student['group_name']}")

        print()

except KeyboardInterrupt:

    print()
    print("Consumer stopped.")

finally:

    consumer.close()
    print("Kafka consumer closed.")