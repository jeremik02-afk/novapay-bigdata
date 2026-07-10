## Aquí se va a desarrollar la Tarea 1 - Carga, inspección y limpieza del dataset (Python) - VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

## IMPORTACIONES

from asyncio import FIRST_EXCEPTION

import pandas as pd
import numpy as np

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
