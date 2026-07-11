## Aquí se va a desarrollar la Tarea 4 - Normalizar y estandarizar las columnas de texto (Python) - VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

## IMPORTACIONES

import pandas as pd

df = pd.read_csv("data/transacciones_novapay.csv")

## NORMALIZACIÓN DE COLUMNAS DE TEXTO - rama feature/normalize-text-columns


def clean_text_columns(df):

    print("value_counts de transaction_type antes de la limpieza: ")
    print(df["transaction_type"].value_counts())

    df["transaction_type"] = df["transaction_type"].str.strip().str.upper()
    df["client_id"] = df["client_id"].str.strip()

    print("value_counts de transaction_type despues de la limpieza: ")
    print(df["transaction_type"].value_counts())

    return df


df = clean_text_columns(df)
