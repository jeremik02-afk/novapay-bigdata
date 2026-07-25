import os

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

        for start in range(0, total, batch_size):

            batch = df.iloc[start : start + batch_size]

            docs = batch.to_dict(orient="records")

            self.collection.insert_many(docs)

            print(f"Insertados {start + len(docs)} / {total} documentos")


if __name__ == "__main__":

    import pandas as pd

    df = pd.read_csv("output/clean_transactions.csv")

    loader = MongoLoader()

    loader.connect()

    loader.collection.delete_many({})
    print("Colección limpiada.")

    loader.load_in_batches(df, batch_size=25000)

    print("\n================ RESUMEN FINAL ================")

    print("\n--- Validación de carga ---")
    print("Filas en CSV:", len(df))
    print("Documentos en MongoDB:", loader.collection.count_documents({}))
