import pymongo
import os
from dotenv import load_dotenv

load_dotenv()


class get_all_data_from_mongo:
    def __init__(self):
        self.conection = os.getenv("CONNECTION","mongodb://localhost:27017/")
        self.db_name = "data"
        self.client = pymongo.MongoClient(self.conection)
        self.data = None
        self.df = None

    def connect_and_create_db(self,collection_name):
        print(self.client)
        my_db = self.client[self.db_name]
        my_coll = my_db[collection_name]
        return my_coll

    def get_all(self,collection_name):
        collection = self.connect_and_create_db(collection_name)
        data = collection.find({},{"_id":0})
        data_list = list(data)
        for d in data:
            print({"the data from the DB":d})
        return {"the data from the DB":data_list}

