from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/processed/retail_r5_clean.csv"


def test_cleaned_file_exists():
    assert FILE.exists()


def test_cleaned_data_is_not_empty():
    df = pd.read_csv(FILE, low_memory=False)
    assert len(df) > 0


def test_exact_duplicates_removed():
    df = pd.read_csv(FILE, low_memory=False)
    assert df.duplicated().sum() == 0
