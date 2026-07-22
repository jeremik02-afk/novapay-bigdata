## Aquí se va a desarrollar la Tarea 2 - Transformación y enriquecimiento de columnas (Python). VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

import numpy as np

## COLUMNA QUARTER - insumo para segmentación en Power BI


def create_quarter(df):
    df["trimestre"] = (
        "Q" + df["fecha"].dt.quarter.astype(str) + "-" + df["fecha"].dt.year.astype(str)
    )

    return df


## COLUMNA AMOUNT_RANGE - insumo para segmentación en Power BI


def classify_amount(amount):
    if amount < 50:
        return "BAJO"
    elif amount < 500:
        return "MEDIO"
    else:
        return "ALTO"


def create_amount_range(df):
    df["monto_rango"] = df["monto"].apply(classify_amount)

    return df


## COLUMNA COMMISSION_PERCENTAGE - insumo para identificar transacciones rentables


def create_commission_pct(df):
    commission_pct = (df["comision"] / df["monto"] * 100).round(2)
    df["porcentaje_de_comision"] = np.where(df["monto"] != 0, commission_pct, 0.0)

    return df


## COLUMNA IS_HIGH_VALUE_TRANSACTION - insumo para identificar transacciones de alto impacto


def create_high_value_flag(df):
    df["transaccion_de_alto_valor"] = (df["monto"] >= 500) & (
        df["estado"] == "COMPLETADA"
    )

    return df


## PIPELINE DE TRANSFORMACIÓN - función compuesta para enriquecer el dataset limpio


def run_transformation_pipeline(df):

    df = create_quarter(df)
    df = create_amount_range(df)
    df = create_commission_pct(df)
    df = create_high_value_flag(df)

    return df
