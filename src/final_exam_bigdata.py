import pandas as pd

from cleaning import run_cleaning_pipeline


def main():

    df = pd.read_csv("data/transacciones_novapay.csv")

    # Dimensiones originales para comparar en el resumen final
    original_rows = df.shape[0]
    original_columns = df.shape[1]

    df = run_cleaning_pipeline(df)

    print("\nDataset después de limpieza:")
    print(df.shape)
    print(df.head())


if __name__ == "__main__":
    main()
