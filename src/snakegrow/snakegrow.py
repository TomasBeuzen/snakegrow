import pandas as pd


def growth_rate(start_mm: float, end_mm: float, days: int) -> float:
    """Calculate growth rate in millimetres per day between two captures.

    Parameters
    ----------
    start_mm : float
        Body length in millimetres at the first capture.
    end_mm : float
        Body length in millimetres at the second capture.
    days : int
        Days between the two captures.

    Returns
    -------
    float
        Growth rate in millimetres per day.

    Examples
    --------
    >>> growth_rate(500, 600, 100)
    1.0
    """
    return (end_mm - start_mm) / days


def load_growth_data(path: str) -> pd.DataFrame:
    """Load gartersnake growth data from a CSV file into a DataFrame.

    Parameters
    ----------
    path : str
        Path to the growth data CSV file.

    Returns
    -------
    pandas.DataFrame
        Gartersnake capture-recapture growth data.

    Examples
    --------
    >>> load_growth_data("gartersnake_growth.csv")
    """
    return pd.read_csv(path)


def add_growth_rate(data: pd.DataFrame) -> pd.DataFrame:
    """Add a growth rate column to a gartersnake growth DataFrame.

    Parameters
    ----------
    data : pandas.DataFrame
        Must contain `body_length_start_mm`, `body_length_end_mm`,
        and `days_between_captures` columns.

    Returns
    -------
    pandas.DataFrame
        A copy of `data` with a new `growth_rate_mm_per_day` column.

    Examples
    --------
    >>> add_growth_rate(data)
    """
    data = data.copy()
    data["growth_rate_mm_per_day"] = (
        data["body_length_end_mm"] - data["body_length_start_mm"]
    ) / data["days_between_captures"]
    return data
