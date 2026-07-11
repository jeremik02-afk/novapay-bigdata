## Aquí se va a desarrollar la Tarea 1 - Carga, inspección y limpieza del dataset (Python) - VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

## IMPORTACIONES

import numpy as np
import pandas as pd

df = pd.read_csv("data/transacciones_novapay.csv")

# Dimensiones originales para comparar en el resumen final
original_rows = df.shape[0]
original_columns = df.shape[1]

## INSPECCIÓN INICIAL - rama feature/initial-inspection


def initial_inspection(df):

    print("Dimensiones del dataset: ")
    print(df.shape)
    print("Tipos de datos: ")
    print(df.dtypes)
    print("valores nulos x columna:")
    print(df.isnull().sum())
    print("porcentaje de valores nulos: ")
    print(df.isnull().sum() / df.shape[0] * 100)
    print("valores duplicados: ")
    print(df.duplicated().sum())

    return df


df = initial_inspection(df)

## ELIMINACIÓN DE DUPLICADOS - rama feature/remove-duplicates


def remove_duplicates(df):
    # Filas completamente duplicadas
    print("eliminando filas completamente duplicadas...")
    df = df.drop_duplicates()
    print("se eliminaron ", original_rows - df.shape[0], " filas duplicadas")
    # Duplicados en id_transaccion
    print("duplicados en id_transaccion: ")
    id_trans_before = df[df.duplicated(subset=["id_transaccion"], keep="first")]
    print(id_trans_before.shape[0])
    print("limpieza de id_transaccion duplicados...")
    while id_trans_before.shape[0] != 0:
        df = df.drop_duplicates(subset=["id_transaccion"], keep="first")
        id_trans_after = df[df.duplicated(subset=["id_transaccion"], keep="first")]
        print(
            "se eliminaron ",
            id_trans_before.shape[0] - id_trans_after.shape[0],
            " filas duplicadas en id_transaccion",
        )
    else:
        print("no hay duplicados en id_transaccion")

    return df


df = remove_duplicates(df)


def clean_text_columns(df):

    print("value_counts de tipo_transaccion antes de la limpieza: ")
    print(df["tipo_transaccion"].value_counts())

    df["tipo_transaccion"] = df["tipo_transaccion"].str.replace(
        "RETIROe", "RETIRO", regex=False
    )
    df["tipo_transaccion"] = df["tipo_transaccion"].str.strip().str.upper()
    df["cliente_id"] = df["cliente_id"].str.strip()

    print("value_counts de tipo_transaccion despues de la limpieza: ")
    print(df["tipo_transaccion"].value_counts())

    return df


df = clean_text_columns(df)

## FUNCIÓN COMPUESTA PARA EL PIPELINE - rama fix/final-exam-pipeline-import


def clean_data(df):
    df = initial_inspection(df)
    df = remove_duplicates(df)
    df = clean_text_columns(df)

    return df
