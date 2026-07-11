## Normalización de columnas de texto - rama feature/normalize-text-columns

import pandas as pd


def clean_text_columns(df):
    print("value_counts de transaction_type antes de la limpieza:")
    print(df["transaction_type"].value_counts())

    df["transaction_type"] = df["transaction_type"].str.strip().str.upper()
    df["client_id"] = df["client_id"].str.strip()

    print("value_counts de transaction_type despues de la limpieza:")
    print(df["transaction_type"].value_counts())

    return df
