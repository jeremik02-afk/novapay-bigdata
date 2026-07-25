import pandas as pd

from analysis import run_analysis_pipeline
from cleaning import run_cleaning_pipeline
from transformation import run_transformation_pipeline


def main():

    df = pd.read_csv("data/transacciones_novapay.csv")

    # Dimensiones originales para comparar en el resumen final
    original_rows = df.shape[0]
    original_columns = df.shape[1]

    # Pipeline cleaning
    print("=" * 70)
    print("CLEANING PIPELINE")
    print("=" * 70)

    df = run_cleaning_pipeline(df)

    print("\nDataset después de limpieza:")
    print(df.shape)
    print(df.head())

    # Pipeline transformation
    df = run_transformation_pipeline(df)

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
    print("Se exportó el resumen de la tasa de rechazo a la carpeta output.")

    # Pipeline analysis
    print("=" * 70)
    print("ANALYSIS PIPELINE")
    print("=" * 70)
    print("\nSe exportó el resumen de la tasa de rechazo a la carpeta output.")

    df = run_analysis_pipeline(df)


if __name__ == "__main__":
    main()
