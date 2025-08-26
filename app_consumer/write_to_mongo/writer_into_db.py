import pymongo
import os
from dotenv import load_dotenv

load_dotenv()


class cech_data:
    def __init__(self):
        self.conection = os.getenv("CONNECTION")
        self.db_name = os.getenv("DB_NAME","IranMalDB")
        self.client = pymongo.MongoClient(self.conection)
        self.data = None
        self.df = None

    def connect_and_read(self):
        my_db = self.client[self.db_name]
        my_coll = my_db["tweets"]
        self.data = my_coll.find().limit(15).to_list()


