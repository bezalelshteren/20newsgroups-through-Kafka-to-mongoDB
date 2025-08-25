import json
from kafka import KafkaProducer


# Producer config
def get_producer_config():
    producer = KafkaProducer(
        bootstrap_servers=['localhost:9092'],
        value_serializer=lambda x: json.dumps(x).encode('utf-8')
    )
    print(producer.config)
    return producer



# producer send message
def publish_message_with_key(producer, topic, key, message):

    producer.send(topic, key=key, value=message)
    producer.flush()

pro = get_producer_config()
publish_message_with_key(pro, "interesting", b"my-key", {"msg": "hi bezalel walcame !!"})

"""
      שולח הודעה ל-Kafka

      פרמטרים:
      producer: אובייקט KafkaProducer
      topic (str): שם הטופיק
      key (bytes): המפתח של ההודעה
      value (dict): תוכן ההודעה

      מחזיר:
      None
"""