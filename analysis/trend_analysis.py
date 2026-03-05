import pandas as pd


def calculate_trend_metrics(df, date_col, value_col):
    """
    Calculates:
    - 3-period moving average
    - Overall growth rate
    - Average period-over-period growth
    """

    df = df.copy()

    # Moving Average
    df["moving_avg"] = df[value_col].rolling(window=3).mean()

    # Overall growth
    initial_value = df[value_col].iloc[0]
    final_value = df[value_col].iloc[-1]
    overall_growth_rate = (final_value - initial_value) / initial_value

    # Period-over-period growth
    df["pct_change"] = df[value_col].pct_change()
    avg_growth_rate = df["pct_change"].mean()

    return {
        "overall_growth_rate": overall_growth_rate,
        "average_period_growth": avg_growth_rate,
        "moving_average_series": df["moving_avg"]
    }