from kafka import KafkaConsumer
import json

def get_consumer_events(topic):
    consumer = KafkaConsumer(
        topic,
        group_id='interesting',
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        bootstrap_servers=['localhost:9092'],
        consumer_timeout_ms=10000
    )
    return consumer

for msg in get_consumer_events("my_topic"):
    print(f"key={msg.key}, value={msg.value}")
