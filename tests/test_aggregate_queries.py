import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "mongo"))

from aggregate_queries import MongoAggregate


class FakeCursor:
    def __init__(self, documents):
        self._documents = documents

    def sort(self, field, direction):
        self._documents = sorted(
            self._documents, key=lambda doc: doc[field], reverse=(direction == -1)
        )
        return self

    def limit(self, n):
        self._documents = self._documents[:n]
        return self

    def __iter__(self):
        return iter(self._documents)


class FakeCollection:
    def __init__(self, documents):
        self._documents = documents

    def find(self, query, projection=None):
        matched = [doc for doc in self._documents if self._matches(doc, query)]

        if projection:
            fields = [field for field, include in projection.items() if include]
            matched = [
                {field: doc[field] for field in fields if field in doc}
                for doc in matched
            ]

        return FakeCursor(matched)

    @staticmethod
    def _matches(doc, query):
        for field, condition in query.items():
            value = doc.get(field)
            if isinstance(condition, dict):
                if "$gt" in condition and not value > condition["$gt"]:
                    return False
            elif value != condition:
                return False
        return True


def _transaction(client_id, transaction_type, amount, province, status):
    return {
        "client_id": client_id,
        "transaction_type": transaction_type,
        "amount": amount,
        "province": province,
        "status": status,
    }


def test_find_high_value_transactions_filters_sorts_projects_and_limits():
    completed_high = [
        _transaction(f"CLI{i}", "DEPOSITO", 501 + i, "Panama", "COMPLETED")
        for i in range(15)
    ]
    non_completed = [
        _transaction("CLI-PENDIENTE", "RETIRO", 450, "Colon", "PENDING"),
        _transaction("CLI-RECHAZADA", "TRANSFERENCIA", 400, "Herrera", "REJECTED"),
    ]
    completed_low = [
        _transaction("CLI-BAJO", "PAGO_SERVICIO", 100, "Chiriqui", "COMPLETED"),
    ]

    documents = completed_high + non_completed + completed_low
    collection = FakeCollection(documents)
    aggregate = MongoAggregate()

    results = aggregate.find_high_value_transactions(collection)

    assert len(results) == 10
    assert all(
        set(doc.keys()) == {"client_id", "transaction_type", "amount", "province"}
        for doc in results
    )
    assert [doc["amount"] for doc in results] == sorted(
        (doc["amount"] for doc in results), reverse=True
    )

    non_completed_amounts = [doc["amount"] for doc in non_completed]
    min_result_amount = min(doc["amount"] for doc in results)
    assert min_result_amount > max(non_completed_amounts)
