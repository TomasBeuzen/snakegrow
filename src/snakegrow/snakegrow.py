import pandas as pd


def growth_rate(start_mm: float, end_mm: float, days: int) -> float:
    """Calculate growth rate in millimetres per day between two captures."""
    return (end_mm - start_mm) / days


def load_growth_data(path: str) -> pd.DataFrame:
    """Load gartersnake growth data from a CSV file into a DataFrame."""
    return pd.read_csv(path)


def add_growth_rate(data: pd.DataFrame) -> pd.DataFrame:
    """Add a growth rate column to a gartersnake growth DataFrame."""
    data = data.copy()
    data["growth_rate_mm_per_day"] = (
        data["body_length_end_mm"] - data["body_length_start_mm"]
    ) / data["days_between_captures"]
    return data
