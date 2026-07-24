import os

import pandas as pd
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

df = pd.read_csv("output/clean_transactions.csv")


class MongoLoader:

    def connect(self, uri=None):

        uri = uri or os.environ.get("MONGO_URI", "mongodb://localhost:27017/")

        self.client = MongoClient(uri)

        self.client.admin.command("ping")

        self.collection = self.client["novapay_db"]["transactions"]

        print("Conexión establecida correctamente.")
        
    def load_in_batches(self, df, batch_size=25000)


if __name__ == "__main__":

    loader = MongoLoader()
    loader.connect()
