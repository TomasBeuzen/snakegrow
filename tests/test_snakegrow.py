import matplotlib
import pandas as pd
import pytest

from snakegrow.datasets import load_sample_gartersnake_data
from snakegrow.plotting import plot_growth_rate
from snakegrow.snakegrow import add_growth_rate, growth_rate, load_growth_data


@pytest.fixture
def sample_growth_data():
    """A small, hand-checkable growth dataset."""
    return pd.DataFrame(
        {
            "sex": ["male", "female", "female"],
            "body_length_start_mm": [500, 400, 450],
            "body_length_end_mm": [600, 430, 450],
            "days_between_captures": [100, 60, 50],
        }
    )


@pytest.fixture
def growth_csv(tmp_path, sample_growth_data):
    """Write the sample data to a temporary CSV and yield its path."""
    path = tmp_path / "growth.csv"
    sample_growth_data.to_csv(path, index=False)
    yield path  # <--- setup above, teardown below
    path.unlink()


def test_load_growth_data(growth_csv):
    """Test loading growth data from a CSV file."""
    data = load_growth_data(growth_csv)
    assert data.shape == (3, 4), "Unexpected shape"
    assert data["body_length_start_mm"].tolist() == [500, 400, 450]


def test_growth_rate():
    """Test growth rate calculation between two captures."""
    assert growth_rate(500, 600, 100) == 1.0, "Growth rate calculated incorrectly!"


def test_add_growth_rate(sample_growth_data):
    """Test growth rates are added for every row."""
    actual = add_growth_rate(sample_growth_data)
    expected = [1.0, 0.5, 0.0]
    assert "growth_rate_mm_per_day" in actual.columns, "Column not added"
    assert actual["growth_rate_mm_per_day"].tolist() == expected, "Wrong rates"


def test_plot_growth_rate(sample_growth_data):
    """Test plotting of growth rates."""
    fig = plot_growth_rate(add_growth_rate(sample_growth_data))
    assert isinstance(fig, matplotlib.figure.Figure), "Wrong plot type"
    assert len(fig.axes[0].collections) == 2, "Expected one series per sex"


@pytest.mark.parametrize(
    "obj",
    [
        3.141,
        "growth.csv",
        ["list", "of", "snakes"],
    ],
)
def test_plot_growth_rate_error(obj):
    """Check TypeError raised when a DataFrame is not used."""
    with pytest.raises(TypeError):
        plot_growth_rate(obj)


def test_integration(sample_growth_data):
    """Test add_growth_rate() and plot_growth_rate() workflow."""
    fig = plot_growth_rate(add_growth_rate(sample_growth_data))
    axis = fig.axes[0]
    assert isinstance(fig, matplotlib.figure.Figure), "Wrong plot type"
    assert axis.get_xlabel() == "Body length at first capture (mm)"
    assert [t.get_text() for t in axis.get_legend().get_texts()] == ["female", "male"]


def test_regression():
    """Regression test for the bundled gartersnake dataset."""
    data = add_growth_rate(load_sample_gartersnake_data())
    rates = data["growth_rate_mm_per_day"]
    assert len(data) == 163, "Row count has changed"
    assert rates.mean() == pytest.approx(0.182581, abs=1e-6), "Mean rate changed"
    assert rates.max() == pytest.approx(1.138614, abs=1e-6), "Max rate changed"


@pytest.mark.mpl_image_compare
def test_plot_growth_rate_image():
    """Compare the growth rate plot against a stored baseline image."""
    data = pd.DataFrame(
        {
            "sex": ["male", "female", "female"],
            "body_length_start_mm": [500, 400, 450],
            "body_length_end_mm": [600, 430, 450],
            "days_between_captures": [100, 60, 50],
        }
    )
    return plot_growth_rate(add_growth_rate(data))


def test_load_growth_data_relative_path(monkeypatch, tmp_path, sample_growth_data):
    """Test a relative path resolves against the working directory."""
    sample_growth_data.to_csv(tmp_path / "growth.csv", index=False)
    monkeypatch.chdir(tmp_path)
    assert load_growth_data("growth.csv").shape == (3, 4)
