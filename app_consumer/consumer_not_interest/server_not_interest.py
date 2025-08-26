from fastapi import FastAPI
from app_consumer.write_to_mongo.writer_into_db import Write_to_mongo
from app_consumer.consumer_for_both.consumer_interface import Consumer
from app_consumer.consumer_for_both.get_all_data import get_all_data_from_mongo
import uvicorn
from dotenv import load_dotenv
import os

load_dotenv()

topic = os.getenv("TOPIC_NOT_INTEREST")
group ="not_interesting"
get_data = get_all_data_from_mongo()
consumer = Consumer(topic,group)#,group = os.getenv("GROUP_NAME")
write_mongo = Write_to_mongo()

app = FastAPI()


@app.get("/")
def get_the_data_from_kafka_to_db():
    try:
        all_data = consumer.get_consumer_events()
        for data in all_data:
            dict_data = {"message":data.value}
            write_mongo.write_into_mongo(os.getenv("COLLECTION_NOT_INTEREST"),dict_data)
            print(dict_data,"write to mongo successfully")
        return {"its close":"12312313" }
    except Exception as e:
        raise e

@app.get("/get_data")
def get_all_data():
    data = get_data.get_all(os.getenv("COLLECTION_NOT_INTEREST"))
    return data

if __name__ == "__main__":
    uvicorn.run(app,host="0.0.0.0",port=8007)