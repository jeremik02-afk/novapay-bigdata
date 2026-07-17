## Aquí se va a desarrollar la Tarea 2 - Transformación y enriquecimiento de columnas (Python). VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

def transform_data (df):

    pass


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
