from snakegrow.snakegrow import growth_rate


def test_growth_rate():
    """Test growth rate calculation between two captures."""
    assert growth_rate(500, 600, 100) == 1.0, "Growth rate calculated incorrectly!"
