from kafka import KafkaConsumer
from dotenv import load_dotenv
import os
import json

load_dotenv("..app_consumer/.env")

# topic = os.getenv("TOPIC_INTEREST","interest")
# group = os.getenv("GROUP_NAME","interest_group")

class Consumer:
    def __init__(self,topic,group):#group
        self.topic_name = topic
        self.group_name = group


    def get_consumer_events(self):
        consumer = KafkaConsumer(
            self.topic_name,
            value_deserializer=lambda m: json.loads(m.decode('utf-8')),
            bootstrap_servers=['localhost:9092'],
            consumer_timeout_ms=10000,
            auto_offset_reset='earliest'
            ,group_id=self.group_name
        )
        return consumer

# p = Consumer(topic)
# o = p.get_consumer_events()
#
# for msg in o:
#     print(type(msg.value),f"value={msg.value}")
