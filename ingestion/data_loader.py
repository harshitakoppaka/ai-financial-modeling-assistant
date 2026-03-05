import pandas as pd


def load_and_validate_csv(file):
    df = pd.read_csv(file)

    # Detect date column
    date_col = None
    for col in df.columns:
        try:
            df[col] = pd.to_datetime(df[col])
            date_col = col
            break
        except Exception:
            continue

    if date_col is None:
        raise ValueError("No valid date column found.")

    df = df.sort_values(by=date_col)

    # Detect numeric column
    numeric_cols = df.select_dtypes(include=["float64", "int64"]).columns
    if len(numeric_cols) == 0:
        raise ValueError("No numeric financial column found.")

    value_col = numeric_cols[0]

    return df[[date_col, value_col]], date_col, value_col