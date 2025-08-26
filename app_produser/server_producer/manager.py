from app_produser.produser.produser import Producer
from app_produser.data.data_manager import Data_manager
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path="..app_produser/.env")

class Manager:
    def __init__(self):
        self.data_manager = Data_manager()
        self.kafka_produser = Producer()
        self.topic_name_interest = os.getenv("TOPIC_INTEREST","interest")
        self.topic_name_not_interest = os.getenv("TOPIC_NOT_INTEREST","not_interest")
        self.data_list_interesnt = None
        self.data_list_not_interesnt = None


    def manage_data_to_the_server(self):
        self.data_list_interesnt, self.data_list_not_interesnt = self.data_manager.read_the_data()
        for massege_interest in self.data_list_interesnt:
            self.kafka_produser.publish_message(self.topic_name_interest,massege_interest)
        for massege_not_interest in self.data_list_not_interesnt:
            self.kafka_produser.publish_message(self.topic_name_not_interest,massege_not_interest)
        return self.data_list_interesnt ,self.data_list_not_interesnt