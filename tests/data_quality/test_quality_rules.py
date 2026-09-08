import pandas as pd

from src.quality.validator import DataQualityValidator


def build_valid_dataframe():
    return pd.DataFrame(
        {
            "transaction_id": [1, 2],
            "date": ["2025-01-01", "2025-01-02"],
            "client_id": ["CLI1000", "CLI1001"],
            "transaction_type": ["DEPOSITO", "RETIRO"],
            "channel": ["APP", "WEB"],
            "amount": [100.0, 750.0],
            "commission": [2.0, 5.0],
            "province": ["Panama", "Chiriqui"],
            "status": ["COMPLETED", "COMPLETED"],
            "payment_method": ["TARJETA", "EFECTIVO"],
            "quarter": ["Q1-2025", "Q1-2025"],
            "amount_range": ["MEDIUM", "HIGH"],
            "commission_percentage": [2.0, 0.67],
            "is_high_value_transaction": [False, True],
        }
    )


def test_valid_dataset_passes_critical_rules():
    df = build_valid_dataframe()

    validator = DataQualityValidator()
    report = validator.validate(df)

    assert report["critical_failures"] == 0


def test_duplicate_transaction_id_fails():
    df = build_valid_dataframe()
    df.loc[1, "transaction_id"] = 1

    validator = DataQualityValidator()
    report = validator.validate(df)

    duplicate_rule = next(
        rule
        for rule in report["rules"]
        if rule["rule_id"] == "DQ-003"
    )

    assert duplicate_rule["status"] == "FAIL"


def test_negative_amount_fails():
    df = build_valid_dataframe()
    df.loc[0, "amount"] = -10

    validator = DataQualityValidator()
    report = validator.validate(df)

    amount_rule = next(
        rule
        for rule in report["rules"]
        if rule["rule_id"] == "DQ-007"
    )

    assert amount_rule["status"] == "FAIL"
