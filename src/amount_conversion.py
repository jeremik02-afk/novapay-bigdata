## Aquí se va a desarrollar la Tarea 5 - Convertir y validar el tipo de dato del campo amount (Python) - VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

## IMPORTACIONES

import pandas as pd
import numpy as np

df = pd.read_csv("data/transacciones_novapay.csv")

## CONVERSIÓN Y VALIDACIÓN DE MONTO - rama feature/convert-amount-type


def clean_amount(df):

    df["monto"] = df["monto"].astype(str).str.replace("$", "", regex=False)
    df["monto"] = pd.to_numeric(df["monto"], errors="coerce")

    print("valores negativos encontrados: ")
    print((df["monto"] < 0).sum())

    df.loc[df["monto"] < 0, "monto"] = np.nan

    print("valores que fallaron la conversion a numerico: ")
    print(df["monto"].isnull().sum())

    return df


df = clean_amount(df)
