
from kafka import KafkaProducer
import json, time
from data_generator.generator import vitals

producer = KafkaProducer(
    bootstrap_servers='kafka:9092',
    value_serializer=lambda v: json.dumps(v).encode()
)

while True:
    d = vitals()
    producer.send("vitals", d)
    print("Vitals:", d)
    time.sleep(0.05)
