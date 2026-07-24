import os

import pandas as pd
from dotenv import load_dotenv
from pymongo import ASCENDING, MongoClient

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

    def create_indexes(self):

        self.collection.create_index([("cliente_id", ASCENDING)])

        self.collection.create_index([("provincia", ASCENDING), ("estado", ASCENDING)])

    def aggregate_by_province(self):

        pipeline = [
            {
                "$group": {
                    "_id": "$provincia",
                    "total_transactions": {"$sum": 1},
                    "total_amount": {"$sum": "$monto"},
                }
            },
            {"$sort": {"total_amount": -1}},
        ]

        return list(self.collection.aggregate(pipeline))

    def aggregate_completed_by_type(self):

        pipeline = [
            {"$match": {"estado": "COMPLETADA"}},
            {
                "$group": {
                    "_id": "$tipo_transaccion",
                    "total_amount": {"$sum": "$monto"},
                }
            },
        ]

        return list(self.collection.aggregate(pipeline))


if __name__ == "__main__":

    df = pd.read_csv("output/clean_transactions.csv")

    loader = MongoLoader()

    loader.connect()

    loader.collection.delete_many({})
    print("Colección limpiada.")

    loader.load_in_batches(df, batch_size=25000)

    loader.create_indexes()

    print("\n================= RESUMEN FINAL =================")

    print("\n--- Validación de carga ---")
    print("Filas en CSV:", len(df))
    print("Documentos en MongoDB:", loader.collection.count_documents({}))

    print("\n--- Índices creados ---")
    print(loader.collection.index_information())

    print("\n--- Transaciones por provincia")
    province_results = loader.aggregate_by_province()
    for doc in province_results:
        print(doc)

    print("\n--- Monto por tipo de transacción completada")
    type_results = loader.aggregate_completed_by_type()
    for doc in type_results:
        print(doc)
