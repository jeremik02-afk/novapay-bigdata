class MongoAggregate:

    def aggregate_by_province(self, collection):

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

        return list(collection.aggregate(pipeline))

    def aggregate_completed_by_type(self, collection):

        pipeline = [
            {"$match": {"estado": "COMPLETADA"}},
            {
                "$group": {
                    "_id": "$tipo_transaccion",
                    "total_amount": {"$sum": "$monto"},
                }
            },
        ]

        return list(collection.aggregate(pipeline))


if __name__ == "__main__":

    from load_batches import MongoLoader

    loader = MongoLoader()

    loader.connect()

    aggregate = MongoAggregate()

    print("\n--- Transacciones por provincia ---")

    province_results = aggregate.aggregate_by_province(loader.collection)

    for doc in province_results:
        print(doc)

    print("\n--- Monto por tipo de transacción completada ---")

    type_results = aggregate.aggregate_completed_by_type(loader.collection)

    for doc in type_results:
        print(doc)
