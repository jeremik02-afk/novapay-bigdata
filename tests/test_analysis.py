import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from analysis import export_summary, rejection_rate_by_channel


def test_rejection_rate_by_channel_returns_percentage_sorted_desc():
    raw_transactions_df = pd.DataFrame(
        {
            "canal": ["WEB", "WEB", "WEB", "WEB", "APP", "APP"],
            "estado": [
                "RECHAZADA",
                "RECHAZADA",
                "COMPLETADA",
                "COMPLETADA",
                "RECHAZADA",
                "COMPLETADA",
            ],
        }
    )

    summary_df = rejection_rate_by_channel(raw_transactions_df)

    assert list(summary_df.columns) == ["channel", "rejection_rate"]
    assert summary_df["rejection_rate"].tolist() == [50.0, 50.0]
    assert summary_df["rejection_rate"].is_monotonic_decreasing


def test_export_summary_writes_readable_csv_with_one_row_per_channel(tmp_path):
    raw_transactions_df = pd.DataFrame(
        {
            "canal": ["WEB", "APP", "AGENTE", "ATM"],
            "estado": ["RECHAZADA", "COMPLETADA", "PENDIENTE", "RECHAZADA"],
        }
    )
    output_path = tmp_path / "channel_summary.csv"

    export_summary(raw_transactions_df, output_path)
    reread_summary_df = pd.read_csv(output_path)

    assert reread_summary_df.shape == (4, 2)
    assert list(reread_summary_df.columns) == ["channel", "rejection_rate"]
