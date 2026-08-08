## Aquí se va a desarrollar la Tarea 2 - Transformación y enriquecimiento de columnas (Python). VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

import numpy as np

## TRADUCCIÓN DE COLUMNAS - alinea el dataset con el esquema en inglés de mongo/schema.md

COLUMN_TRANSLATIONS = {
    "id_transaccion": "transaction_id",
    "fecha": "date",
    "cliente_id": "client_id",
    "tipo_transaccion": "transaction_type",
    "canal": "channel",
    "monto": "amount",
    "comision": "commission",
    "provincia": "province",
    "estado": "status",
    "metodo_pago": "payment_method",
}

STATUS_TRANSLATIONS = {
    "COMPLETADA": "COMPLETED",
    "PENDIENTE": "PENDING",
    "RECHAZADA": "REJECTED",
}


def translate_columns(df):
    df = df.rename(columns=COLUMN_TRANSLATIONS)
    df["status"] = df["status"].replace(STATUS_TRANSLATIONS)

    return df


## COLUMNA QUARTER - insumo para segmentación en Power BI


def create_quarter(df):
    df["quarter"] = (
        "Q" + df["date"].dt.quarter.astype(str) + "-" + df["date"].dt.year.astype(str)
    )

    return df


## COLUMNA AMOUNT_RANGE - insumo para segmentación en Power BI


def classify_amount(amount):
    if amount < 50:
        return "LOW"
    elif amount < 500:
        return "MEDIUM"
    else:
        return "HIGH"


def create_amount_range(df):
    df["amount_range"] = df["amount"].apply(classify_amount)

    return df


## COLUMNA COMMISSION_PERCENTAGE - insumo para identificar transacciones rentables


def create_commission_pct(df):
    commission_pct = (df["commission"] / df["amount"] * 100).round(2)
    df["commission_percentage"] = np.where(df["amount"] != 0, commission_pct, 0.0)

    return df


## COLUMNA IS_HIGH_VALUE_TRANSACTION - insumo para identificar transacciones de alto impacto


def create_high_value_flag(df):
    df["is_high_value_transaction"] = (df["amount"] >= 500) & (
        df["status"] == "COMPLETED"
    )

    return df


## PIPELINE DE TRANSFORMACIÓN - función compuesta para enriquecer el dataset limpio


def run_transformation_pipeline(df):

    print("\n")
    print("=" * 70)
    print("TRANSFORMATION PIPELINE")
    print("=" * 70)

    df = translate_columns(df)
    df = create_quarter(df)
    df = create_amount_range(df)
    df = create_commission_pct(df)
    df = create_high_value_flag(df)

    print("\nDataset después de transformación:")
    print(df.shape)

    print("\n--- Primeras 5 filas de TRIMESTRE ---")
    print(df["quarter"].head())

    print("\n--- Primeras 5 filas de RANGO DE MONTO ---")
    print(df["amount_range"].head())

    print("\n--- Primeras 5 filas de PORCENTAJE DE COMISIÓN ---")
    print(df["commission_percentage"].head())

    print("\n--- Primeras 5 filas de TRANSACCIÓN DE ALTO VALOR ---")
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

    return df
