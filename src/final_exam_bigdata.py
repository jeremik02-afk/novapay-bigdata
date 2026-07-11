## Aquí se van a importar los módulos cleaning, transformation y analysis y tiene una función `main()` que ejecuta el pipeline en orden.

import pandas as pd

from analysis import generate_analysis
from cleaning import run_cleaning_pipeline
from transformation import transform_data


def main():

    df = pd.read_csv("data/transacciones_novapay.csv")

    # Dimensiones originales para comparar en el resumen final
    original_rows = df.shape[0]
    original_columns = df.shape[1]

    df = run_cleaning_pipeline(df)
    df = transform_data(df)
    df = generate_analysis(df)


if __name__ == "__main__":
    main()
