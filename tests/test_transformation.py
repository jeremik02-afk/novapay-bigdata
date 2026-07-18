import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from transformation import (
    classify_amount,
    create_amount_range,
    create_commission_pct,
    create_high_value_flag,
    create_quarter,
    run_transformation_pipeline,
)


@pytest.mark.parametrize(
    "amount,expected_range",
    [
        (10, "LOW"),
        (50, "MEDIUM"),
        (499.99, "MEDIUM"),
        (500, "HIGH"),
        (3000, "HIGH"),
    ],
)
def test_classify_amount_returns_expected_range(amount, expected_range):
    assert classify_amount(amount) == expected_range


def test_create_quarter_adds_quarter_column_as_q_year_string():
    raw_transactions_df = pd.DataFrame(
        {
            "date": pd.to_datetime(["2025-02-11", "2025-06-01", "2025-11-30"]),
        }
    )

    transformed_df = create_quarter(raw_transactions_df)

    assert transformed_df["quarter"].tolist() == ["Q1-2025", "Q2-2025", "Q4-2025"]


def test_create_amount_range_applies_classify_amount_to_amount_column():
    raw_transactions_df = pd.DataFrame({"amount": [10, 50, 499.99, 500, 3000]})

    transformed_df = create_amount_range(raw_transactions_df)

    assert transformed_df["amount_range"].tolist() == [
        "LOW",
        "MEDIUM",
        "MEDIUM",
        "HIGH",
        "HIGH",
    ]


def test_create_commission_pct_computes_rounded_percentage_and_handles_zero_amount():
    raw_transactions_df = pd.DataFrame({"commission": [2, 5], "amount": [400, 0]})

    transformed_df = create_commission_pct(raw_transactions_df)

    assert transformed_df["commission_percentage"].tolist() == [0.50, 0.0]


def test_create_high_value_flag_is_true_only_for_completed_and_high_amount():
    raw_transactions_df = pd.DataFrame(
        {
            "amount": [600, 600],
            "status": ["COMPLETED", "PENDING"],
        }
    )

    transformed_df = create_high_value_flag(raw_transactions_df)

    assert transformed_df["is_high_value_transaction"].tolist() == [True, False]
    assert transformed_df["is_high_value_transaction"].dtype == bool


def test_run_transformation_pipeline_enriches_clean_dataset_with_four_derived_columns():
    clean_transactions_df = pd.DataFrame(
        {
            "id_transaccion": [1, 2, 3],
            "date": pd.to_datetime(["2025-02-11", "2025-06-01", "2025-11-30"]),
            "cliente_id": ["CLI1", "CLI2", "CLI3"],
            "tipo_transaccion": ["DEPOSITO", "RETIRO", "PAGO"],
            "canal": ["WEB", "APP", "ATM"],
            "amount": [10, 600, 3000],
            "commission": [1, 5, 0],
            "provincia": ["Panama", "Herrera", "Cocle"],
            "status": ["COMPLETED", "COMPLETED", "PENDING"],
            "metodo_pago": ["BILLETERA_DIGITAL", "TARJETA", "EFECTIVO"],
        }
    )

    transformed_df = run_transformation_pipeline(clean_transactions_df)

    assert transformed_df.shape[1] == 14

    derived_columns = [
        "quarter",
        "amount_range",
        "commission_percentage",
        "is_high_value_transaction",
    ]
    assert transformed_df[derived_columns].isnull().sum().sum() == 0


def test_run_transformation_pipeline_translates_spanish_columns_and_status_values():
    clean_transactions_df = pd.DataFrame(
        {
            "id_transaccion": [1, 2, 3],
            "fecha": pd.to_datetime(["2025-02-11", "2025-06-01", "2025-11-30"]),
            "cliente_id": ["CLI1", "CLI2", "CLI3"],
            "tipo_transaccion": ["DEPOSITO", "RETIRO", "PAGO"],
            "canal": ["WEB", "APP", "ATM"],
            "monto": [10, 600, 3000],
            "comision": [1, 5, 0],
            "provincia": ["Panama", "Herrera", "Cocle"],
            "estado": ["COMPLETADA", "COMPLETADA", "PENDIENTE"],
            "metodo_pago": ["BILLETERA_DIGITAL", "TARJETA", "EFECTIVO"],
        }
    )

    transformed_df = run_transformation_pipeline(clean_transactions_df)

    assert transformed_df.shape[1] == 14
    assert transformed_df["status"].tolist() == ["COMPLETED", "COMPLETED", "PENDING"]
    assert transformed_df["is_high_value_transaction"].tolist() == [False, True, False]
