from importlib.resources import files

import pandas as pd


def load_sample_gartersnake_data() -> pd.DataFrame:
    """Load the bundled sample gartersnake growth dataset as a DataFrame."""
    path = files("snakegrow") / "data" / "gartersnake_growth.csv"
    return pd.read_csv(path)
