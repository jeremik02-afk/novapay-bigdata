import sys
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from text_normalization import clean_text_columns


def test_clean_text_columns_normalizes_transaction_type():
    raw_transactions_df = pd.DataFrame(
        {
            "transaction_type": [" deposit "],
            "client_id": [" client-001 "],
        }
    )

    cleaned_transactions_df = clean_text_columns(raw_transactions_df)

    assert cleaned_transactions_df["transaction_type"].iloc[0] == "DEPOSIT"
