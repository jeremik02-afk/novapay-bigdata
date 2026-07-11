## Aquí se va a desarrollar la Tarea 4 - Normalizar y estandarizar las columnas de texto (Python) - VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

## IMPORTACIONES

import pandas as pd

df = pd.read_csv("data/transacciones_novapay.csv")

## NORMALIZACIÓN DE COLUMNAS DE TEXTO - rama feature/normalize-text-columns


def clean_text_columns(df):

    print("value_counts de tipo_transaccion antes de la limpieza: ")
    print(df["tipo_transaccion"].value_counts())

    df["tipo_transaccion"] = df["tipo_transaccion"].str.strip().str.upper()
    df["cliente_id"] = df["cliente_id"].str.strip()

    print("value_counts de tipo_transaccion despues de la limpieza: ")
    print(df["tipo_transaccion"].value_counts())

    return df


df = clean_text_columns(df)
