import sys
import pandas as pd
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from sample_extractor import extract_dataframe_profile

def test_dataframe_profiler():
    df = pd.DataFrame({
        "User_ID": [1, 2],
        "DOB": ["1990-01-01", "1992-05-10"]
    })
    
    profile = extract_dataframe_profile(df, max_rows=1)
    
    assert "User_ID" in profile["columns"]
    assert profile["columns"]["User_ID"] == "int64"
    assert len(profile["sample"]) == 1
    assert profile["sample"][0]["User_ID"] == 1
