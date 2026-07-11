## Aquí se van a importar los módulos cleaning, transformation y analysis y tiene una función `main()` que ejecuta el pipeline en orden.

import pandas as pd

from cleaning import clean_data
from transformation import transform_data
from analysis import generate_analysis


def main():
    df = pd.read_csv("data/transacciones_novapay.csv")

    df = clean_data(df)
    df = transform_data(df)
    df = generate_analysis(df)


if __name__ == "__main__":
    main()