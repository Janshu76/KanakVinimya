from pathlib import Path

import pandas as pd
import pytest


@pytest.fixture
def bhavcopy_html(tmp_path: Path):
    """Create a tiny MCX-shaped HTML file while retaining the real .xls suffix."""
    def write(name="BhavCopyDateWise_06112026.xls", close=10000, lots=2, date="06 Nov 2026"):
        row = [date, "FUTCOM", " GOLD ", "30NOV2026", "XX", "0", close, close+5, close-5,
               close, close-1, lots, f"{lots*10/1000:.3f} GRMS", "2.00", lots*3]
        headers = ["Date", "Instrument Name", "Symbol", "Expiry Date", "Option Type", "Strike Price",
                   "Open", "High", "Low", "Close", "Previous Close", "Volume(Lots)",
                   "Volume(In 000's)", "Value(Lacs)", "Open Interest(Lots)"]
        path = tmp_path / name
        pd.DataFrame([row], columns=headers).to_html(path, index=False)
        return path
    return write
