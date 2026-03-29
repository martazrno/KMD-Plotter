from __future__ import annotations
import pandas as pd

REQUIRED = ["Mass", "Intensity", "B ion", "Y ion"]
REQUIRED_LOWER = [c.lower() for c in REQUIRED]

def load_excel(path: str) -> pd.DataFrame:

    df = pd.read_excel(path, usecols="A:D")
    normalized = [str(c).strip().lower() for c in df.columns]

    if len(normalized) != 4:
        raise ValueError(f"Expected exactly 4 columns, got {len(normalized)}")

    if normalized != REQUIRED_LOWER:
        raise ValueError(
            "Unexpected column headers/order.\n"
            f"Expected: {REQUIRED}\n"
            f"Got: {list(df.columns)}")
    
    df.columns = REQUIRED
    return df