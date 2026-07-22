import pandas as pd

from cleaning import run_cleaning_pipeline
from transformation import run_transformation_pipeline


def main():

    df = pd.read_csv("data/transacciones_novapay.csv")

    # Dimensiones originales para comparar en el resumen final
    original_rows = df.shape[0]
    original_columns = df.shape[1]

    df = run_cleaning_pipeline(df)

    print("\nDataset después de limpieza:")
    print(df.shape)
    print(df.head())

    df = run_transformation_pipeline(df)

    print("\nDataset después de transformación:")
    print(df.shape)

    print("\n--- Primeras 5 filas de QUARTER ---")
    print(df["quarter"].head())

    print("\n--- Primeras 5 filas de AMOUNT_RANGE ---")
    print(df["amount_range"].head())

    print("\n--- Primeras 5 filas de COMMISSION_PERCENTAGE ---")
    print(df["commission_percentage"].head())

    print("\n--- Primeras 5 filas de IS_HIGH_VALUE_TRANSACTION ---")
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


# añadir mencion de csv rejection rate

if __name__ == "__main__":
    main()
