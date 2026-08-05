import time

import pandas as pd

from load_batches import MongoLoader

BATCH_SIZES = [10_000, 25_000, 50_000]
TOTAL_DOCS = 1_000_000
BENCHMARK_COLLECTION = "transactions_benchmark"


def run_benchmark():

    df = pd.read_csv("data/transacciones_novapay.csv").head(TOTAL_DOCS)

    print(f"Documentos por prueba: {len(df)}")

    loader = MongoLoader()

    loader.connect()

    loader.collection = loader.client["novapay_db"][BENCHMARK_COLLECTION]

    results = []

    for batch_size in BATCH_SIZES:

        loader.collection.delete_many({})

        print(f"\n=== batch_size = {batch_size} ===")

        start = time.time()

        batch_times = loader.load_in_batches(df, batch_size=batch_size)

        total_time = time.time() - start

        avg_batch_time = sum(batch_times) / len(batch_times)

        results.append(
            {
                "batch_size": batch_size,
                "total_time": total_time,
                "avg_batch_time": avg_batch_time,
                "num_batches": len(batch_times),
            }
        )

        print(f"Tiempo total: {total_time:.2f} s")
        print(f"Tiempo promedio por lote: {avg_batch_time:.4f} s")

    loader.collection.drop()

    print("\n================ RESUMEN ================")
    print(f"{'batch_size':>10} | {'tiempo total (s)':>17} | {'tiempo promedio/lote (s)':>25}")

    for r in results:
        print(
            f"{r['batch_size']:>10} | {r['total_time']:>17.2f} | {r['avg_batch_time']:>25.4f}"
        )

    best = min(results, key=lambda r: r["total_time"])

    print(f"\nMejor batch_size: {best['batch_size']} (tiempo total: {best['total_time']:.2f} s)")

    return results


if __name__ == "__main__":

    run_benchmark()
