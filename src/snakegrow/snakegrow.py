def growth_rate(start_mm: float, end_mm: float, days: int) -> float:
    """Calculate growth rate in millimetres per day between two captures."""
    return (end_mm - start_mm) / days
