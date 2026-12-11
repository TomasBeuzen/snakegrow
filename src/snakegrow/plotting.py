import matplotlib.pyplot as plt
import pandas as pd


def plot_growth_rate(data: pd.DataFrame):
    """Plot growth rate against starting body length, coloured by sex."""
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
