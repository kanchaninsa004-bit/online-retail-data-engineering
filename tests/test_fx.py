from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/processed/retail_r8_enriched.csv"


def test_enriched_file_exists():
    assert FILE.exists()


def test_fx_columns_exist():
    df = pd.read_csv(FILE, low_memory=False)
    required = [
        "SalesAmount_GBP",
        "SalesAmount_USD",
        "rate",
        "Quantity",
        "Price"
    ]
    assert all(col in df.columns for col in required)


def test_gbp_calculation():
    df = pd.read_csv(FILE, low_memory=False)
    sample = df.dropna(
        subset=["SalesAmount_GBP", "Quantity", "Price"]
    ).head(100)

    assert len(sample) > 0
    assert np.allclose(
        sample["SalesAmount_GBP"],
        sample["Quantity"] * sample["Price"],
        rtol=1e-5,
        atol=1e-5
    )


def test_usd_calculation():
    df = pd.read_csv(FILE, low_memory=False)
    sample = df.dropna(
        subset=["SalesAmount_USD", "SalesAmount_GBP", "rate"]
    ).head(100)

    assert len(sample) > 0
    assert np.allclose(
        sample["SalesAmount_USD"],
        sample["SalesAmount_GBP"] * sample["rate"],
        rtol=1e-5,
        atol=1e-5
    )
