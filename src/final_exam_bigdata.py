import os

import pandas as pd
from aggregate_queries import MongoAggregate
from dotenv import load_dotenv
from indexes import MongoIndex
from load_batches import MongoLoader
from pymongo import MongoClient

from analysis import run_analysis_pipeline
from cleaning import run_cleaning_pipeline
from transformation import run_transformation_pipeline


def main():

    print("=" * 70)
    print("BIENVENIDO A NOVAPAY PANAMÁ")
    print("=" * 70)

    option = input("\n¿Desea limpiar el dataset? (S/N): ").strip().upper()

    if option == "S":

        df = pd.read_csv("data/transacciones_novapay.csv")

        # Pipeline cleaning
        print("\n")
        print("=" * 70)
        print("CLEANING PIPELINE")
        print("=" * 70)

        df = run_cleaning_pipeline(df)

        print("\nDataset después de limpieza:")
        print(df.shape)
        print(df.head())

        # Pipeline transformation
        df = run_transformation_pipeline(df)

        print("\n")
        print("=" * 70)
        print("TRANSFORMATION PIPELINE")
        print("=" * 70)

        print("\nDataset después de transformación:")
        print(df.shape)

        print("\n--- Primeras 5 filas de TRIMESTRE ---")
        print(df["quarter"].head())

        print("\n--- Primeras 5 filas de RANGO DE MONTO ---")
        print(df["amount_range"].head())

        print("\n--- Primeras 5 filas de PORCENTAJE DE COMISIÓN ---")
        print(df["commission_percentage"].head())

        print("\n--- Primeras 5 filas de TRANSACCIÓN DE ALTO VALOR ---")
        print(df["is_high_value_transaction"].head())

        print("\n--- Primeras 5 filas de las 4 columnas derivadas ---")
        print(
            df[
                [
                    "quarter",
                    "amount_range",
                    "commission_percentage",
                    "is_high_value_transaction",
                ]
            ].head()
        )

        # Exportación del archivo limpio
        df.to_csv("output/clean_transactions.csv", index=False, encoding="utf-8")

        print("\nSe exportó el dataset limpio a la carpeta output.")

        # Pipeline analysis
        print("\n")
        print("=" * 70)
        print("ANALYSIS PIPELINE")
        print("=" * 70)
        print("\nSe exportó el resumen de la tasa de rechazo a la carpeta output.")

        df = run_analysis_pipeline(df)

    else:
        print("\nProceso cancelado")
        return

    option = input("\n¿Desea subir el dataset a MongoDB? (S/N): ").strip().upper()

    if option == "S":

        # Subir csv a MongoDB
        print("\n")
        print("=" * 70)
        print("MONGODB - CARGA")
        print("=" * 70)

        loader = MongoLoader()

        loader.connect()

        loader.collection.delete_many({})
        print("\nColección limpiada.")

        loader.load_in_batches(df)

        print("\n--- Validación de carga ---")
        print("Filas en CSV:", len(df))
        print("Documentos en MongoDB:", loader.collection.count_documents({}))

        # Crear índices de MongoDB
        print("\n")
        print("=" * 70)
        print("MONGODB - ÍNDICES")
        print("=" * 70)

        index = MongoIndex()

        index.create_indexes(loader.collection)

        print("\nÍndices creados en la colección:")
        print(loader.collection.index_information())

        # Hacer consultas de MongoDB
        print("\n")
        print("=" * 70)
        print("MONGODB - CONSULTAS")
        print("=" * 70)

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

        high_value_results = aggregate.find_high_value_transactions(loader.collection)

        for doc in high_value_results:
            print(doc)

    else:
        print("\nProceso finalizado")
        return


if __name__ == "__main__":
    main()
