from importlib.metadata import version

from snakegrow.plotting import plot_growth_rate
from snakegrow.snakegrow import add_growth_rate, growth_rate, load_growth_data

__version__ = version("snakegrow")

__all__ = [
    "add_growth_rate",
    "growth_rate",
    "load_growth_data",
    "plot_growth_rate",
]
