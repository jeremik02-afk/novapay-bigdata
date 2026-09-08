"""
Data Quality reporting utilities.
"""

import json
from datetime import datetime, timezone
from pathlib import Path


def build_quality_report(validation_result: dict, dataset: str) -> dict:
    total_records = 0

    if validation_result["rules"]:
        total_records = validation_result["rules"][0]["total_records"]

    failed_records = max(
        (
            rule["failed_records"]
            for rule in validation_result["rules"]
        ),
        default=0,
    )

    valid_records = max(total_records - failed_records, 0)

    dq_pass_rate = (
        (valid_records / total_records) * 100
        if total_records
        else 0.0
    )

    return {
        "dataset": dataset,
        "execution_timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "total_records": total_records,
        "valid_records": valid_records,
        "invalid_records": failed_records,
        "dq_pass_rate": round(dq_pass_rate, 2),
        "dq_fail_rate": round(100 - dq_pass_rate, 2),
        "total_rules": validation_result["total_rules"],
        "failed_rules": validation_result["failed_rules"],
        "critical_failures": validation_result["critical_failures"],
        "pipeline_status": (
            "FAIL"
            if validation_result["critical_failures"] > 0
            else "PASS"
        ),
        "rules": validation_result["rules"],
    }


def save_quality_report(report: dict, output_path: str) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=2,
            ensure_ascii=False,
        )
