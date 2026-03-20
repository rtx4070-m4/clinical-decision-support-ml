
from kafka import KafkaProducer
import json, time
from data_generator.generator import ehr

producer = KafkaProducer(
    bootstrap_servers='kafka:9092',
    value_serializer=lambda v: json.dumps(v).encode()
)

while True:
    d = ehr()
    producer.send("ehr", d)
    print("EHR:", d)
    time.sleep(0.2)
