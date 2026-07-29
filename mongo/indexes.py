from load_batches import MongoLoader
from pymongo import ASCENDING


class MongoIndex:

    def create_indexes(self, collection):

        collection.create_index([("client_id", ASCENDING)])

        collection.create_index([("province", ASCENDING), ("status", ASCENDING)])

        print("Índices creados correctamente.")
