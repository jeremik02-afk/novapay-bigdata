import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from amount_conversion import clean_amount


def test_clean_amount_converts_and_validates_monto():
    raw_transactions_df = pd.DataFrame(
        {
            "monto": ["$100", "-50", "200", "abc", None],
        }
    )

    cleaned_transactions_df = clean_amount(raw_transactions_df)

    expected_amounts = [100.0, np.nan, 200.0, np.nan, np.nan]
    assert np.allclose(
        cleaned_transactions_df["monto"].tolist(), expected_amounts, equal_nan=True
    )
