import matplotlib.pyplot as plt
import pandas as pd


def plot_growth_rate(data: pd.DataFrame):
    """Plot growth rate against starting body length, coloured by sex.

    Parameters
    ----------
    data : pandas.DataFrame
        Must contain `body_length_start_mm`, `growth_rate_mm_per_day`,
        and `sex` columns.

    Returns
    -------
    matplotlib.figure.Figure
        Scatter plot of growth rate vs. starting body length, with a
        legend distinguishing sexes by colour.

    Examples
    --------
    >>> from snakegrow.snakegrow import load_growth_data, add_growth_rate
    >>> from snakegrow.plotting import plot_growth_rate
    >>> data = add_growth_rate(load_growth_data("gartersnake_growth.csv"))
    >>> plot_growth_rate(data)
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("'data' should be of type 'pandas.DataFrame'.")
    colors = {"male": "tab:blue", "female": "tab:orange", "unknown": "tab:gray"}
    fig, ax = plt.subplots()
    for sex, group in data.groupby("sex"):
        ax.scatter(
            group["body_length_start_mm"],
            group["growth_rate_mm_per_day"],
            color=colors[sex],
            label=sex,
        )
    ax.set_xlabel("Body length at first capture (mm)")
    ax.set_ylabel("Growth rate (mm/day)")
    ax.legend(title="Sex")
    return fig
