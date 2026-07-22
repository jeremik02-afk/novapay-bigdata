## Aquí se va a desarrollar la Tarea 2 - Transformación y enriquecimiento de columnas (Python). VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

import numpy as np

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
    df = df.rename(
        columns={
            "fecha": "date",
            "monto": "amount",
            "comision": "commission",
            "estado": "status",
        }
    )
    df["status"] = (
        df["status"]
        .map(
            {"COMPLETADA": "COMPLETED", "RECHAZADA": "REJECTED", "PENDIENTE": "PENDING"}
        )
        .fillna(df["status"])
    )

    df = create_quarter(df)
    df = create_amount_range(df)
    df = create_commission_pct(df)
    df = create_high_value_flag(df)

    return df
