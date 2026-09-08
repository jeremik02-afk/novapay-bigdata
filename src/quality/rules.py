"""
Data Quality rules for JG360-Tech-Solution.

Each rule returns a boolean Series where:
    True  -> record passes the rule
    False -> record fails the rule
"""

import pandas as pd


ALLOWED_TRANSACTION_TYPES = {
    "DEPOSITO",
    "RETIRO",
    "TRANSFERENCIA",
    "PAGO_SERVICIO",
    "PRESTAMO",
}

ALLOWED_CHANNELS = {
    "APP",
    "WEB",
    "AGENTE",
    "ATM",
}

ALLOWED_STATUSES = {
    "COMPLETED",
    "PENDING",
    "REJECTED",
}

ALLOWED_PAYMENT_METHODS = {
    "TARJETA",
    "EFECTIVO",
    "TRANSFERENCIA_BANCARIA",
    "BILLETERA_DIGITAL",
    "NOT_SPECIFIED",
}

ALLOWED_PROVINCES = {
    "Panama",
    "Chiriqui",
    "Colon",
    "Veraguas",
    "Herrera",
    "Los Santos",
}


def transaction_id_not_null(df: pd.DataFrame) -> pd.Series:
    return df["transaction_id"].notna()


def transaction_id_positive(df: pd.DataFrame) -> pd.Series:
    return df["transaction_id"] > 0


def transaction_id_unique(df: pd.DataFrame) -> pd.Series:
    return ~df["transaction_id"].duplicated(keep=False)


def date_valid(df: pd.DataFrame) -> pd.Series:
    return pd.to_datetime(df["date"], errors="coerce").notna()


def client_id_valid(df: pd.DataFrame) -> pd.Series:
    return (
        df["client_id"].notna()
        & df["client_id"].astype(str).str.strip().ne("")
    )


def amount_valid(df: pd.DataFrame) -> pd.Series:
    return pd.to_numeric(df["amount"], errors="coerce").notna()


def amount_non_negative(df: pd.DataFrame) -> pd.Series:
    return df["amount"] >= 0


def commission_non_negative(df: pd.DataFrame) -> pd.Series:
    return df["commission"].fillna(0) >= 0


def transaction_type_valid(df: pd.DataFrame) -> pd.Series:
    return df["transaction_type"].isin(ALLOWED_TRANSACTION_TYPES)


def channel_valid(df: pd.DataFrame) -> pd.Series:
    return df["channel"].isin(ALLOWED_CHANNELS)


def status_valid(df: pd.DataFrame) -> pd.Series:
    return df["status"].isin(ALLOWED_STATUSES)


def province_valid(df: pd.DataFrame) -> pd.Series:
    return df["province"].isin(ALLOWED_PROVINCES)


def payment_method_valid(df: pd.DataFrame) -> pd.Series:
    return (
        df["payment_method"].isna()
        | df["payment_method"].isin(ALLOWED_PAYMENT_METHODS)
    )


def amount_range_valid(df: pd.DataFrame) -> pd.Series:
    return df["amount_range"].isin({"LOW", "MEDIUM", "HIGH"})


def commission_percentage_valid(df: pd.DataFrame) -> pd.Series:
    return df["commission_percentage"].fillna(-1) >= 0


def high_value_transaction_consistent(df: pd.DataFrame) -> pd.Series:
    expected = (
        (df["amount"] >= 500)
        & (df["status"] == "COMPLETED")
    )

    return df["is_high_value_transaction"] == expected
