import pymongo
import os
from dotenv import load_dotenv

load_dotenv()


class Write_to_mongo:
    def __init__(self):
        self.conection = os.getenv("CONNECTION","mongodb://localhost:27017/")
        self.db_name = os.getenv("DB_NAME","data")
        self.client = pymongo.MongoClient(self.conection)
        self.data = None
        self.df = None

    def connect_and_create_db(self,collection_name):
        my_db = self.client[self.db_name]
        my_coll = my_db[collection_name]
        return my_coll

    def write_into_mongo(self,collection_name,data_to_insert):
        collection = self.connect_and_create_db(collection_name)
        collection.insert_one(data_to_insert)
