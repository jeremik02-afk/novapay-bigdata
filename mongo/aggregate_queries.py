class MongoAggregate:

    def aggregate_by_province(self, collection):

        pipeline = [
            {
                "$group": {
                    "_id": "$province",
                    "total_transactions": {"$sum": 1},
                    "total_amount": {"$sum": "$amount"},
                }
            },
            {"$sort": {"total_amount": -1}},
        ]

        return list(collection.aggregate(pipeline))

    def aggregate_completed_by_type(self, collection):

        pipeline = [
            {"$match": {"status": "COMPLETED"}},
            {
                "$group": {
                    "_id": "$transaction_type",
                    "total_amount": {"$sum": "$amount"},
                }
            },
        ]

        return list(collection.aggregate(pipeline))

    def find_high_value_transactions(self, collection):

        query = {"amount": {"$gt": 500}, "status": "COMPLETED"}

        projection = {
            "_id": 0,
            "client_id": 1,
            "transaction_type": 1,
            "amount": 1,
            "province": 1,
        }

        cursor = (
            collection.find(query, projection).sort("amount", -1).limit(10)
        )

        return list(cursor)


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

    print("\n--- Top 10 transacciones de alto valor ---")

    high_value_results = aggregate.find_high_value_transactions(
        loader.collection
    )

    for doc in high_value_results:
        print(doc)
