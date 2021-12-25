"""
Day 063 - Semantic Column Matcher
src/sample_extractor.py

Extracts schema profiles and data samples from DataFrames for comparison.
"""

import pandas as pd
from typing import Dict

def extract_dataframe_profile(df: pd.DataFrame, max_rows: int = 5) -> Dict[str, any]:
    """Generates a concise profile of a DataFrame, including column names, dtypes, and samples."""
    return {
        "columns": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "sample": df.head(max_rows).to_dict(orient="records")
    }
