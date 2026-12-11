# snakegrow

Calculate and plot gartersnake growth rates from capture-recapture data!

## Installation

```bash
pip install snakegrow
```

## Usage

`snakegrow` can be used to load gartersnake growth data, calculate growth
rates, and plot the results as follows:

```python
from snakegrow.snakegrow import load_growth_data, add_growth_rate
from snakegrow.plotting import plot_growth_rate
import matplotlib.pyplot as plt

data = load_growth_data("gartersnake_growth.csv")
data = add_growth_rate(data)
plot_growth_rate(data)
plt.show()
```

## Data

The sample data in this package is derived from a USGS capture-recapture
study of the San Francisco gartersnake (Rose et al., 2022).