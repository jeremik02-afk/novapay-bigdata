import os
import time

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()


class MongoLoader:

    def connect(self, uri=None):

        uri = uri or os.environ.get("MONGO_URI", "mongodb://localhost:27017/")

        self.client = MongoClient(uri)

        self.client.admin.command("ping")

        self.collection = self.client["novapay_db"]["transactions"]

        print("Conexión establecida correctamente.")

    def load_in_batches(self, df, batch_size=25000):

        total = len(df)

        batch_times = []

        for start in range(0, total, batch_size):

            batch = df.iloc[start : start + batch_size]

            docs = batch.to_dict(orient="records")

            batch_start = time.time()

            self.collection.insert_many(docs)

            batch_times.append(time.time() - batch_start)

            print(f"Insertados {start + len(docs)} / {total} documentos")

        return batch_times
