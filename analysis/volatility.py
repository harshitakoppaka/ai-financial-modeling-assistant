import pandas as pd
import numpy as np


def calculate_volatility_metrics(df, value_col):
    """
    Calculates:
    - Standard deviation
    - Rolling volatility (3-period)
    - Coefficient of variation
    """

    df = df.copy()

    # Standard deviation
    std_dev = df[value_col].std()

    # Rolling volatility
    rolling_volatility = df[value_col].rolling(window=3).std()

    # Coefficient of variation (risk relative to mean)
    mean_value = df[value_col].mean()
    coef_variation = std_dev / mean_value if mean_value != 0 else 0

    return {
        "standard_deviation": std_dev,
        "coefficient_of_variation": coef_variation,
        "rolling_volatility_series": rolling_volatility
    }