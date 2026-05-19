import pandas as pd
import numpy as np

def load_data(filepath):
    """
    Load CSV dataset

    Args:
        filepath (str): path to csv

    Returns:
        DataFrame
    """

    df = pd.read_csv(filepath)

    return df


def process_timestamp(df):
    """
    Convert timestamp and create time features
    """

    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    df["hour"] = (
        df["timestamp"]
        .dt.hour
    )

    df["day"] = (
        df["timestamp"]
        .dt.day
    )

    df["weekday"] = (
        df["timestamp"]
        .dt.weekday
    )

    return df

##Current dataset has none, but might help in future
def handle_missing_values(df):
    """
    Fill missing values
    """

    numeric_cols = df.select_dtypes(
        include=np.number
    ).columns


    df[numeric_cols] = (
        df[numeric_cols]
        .fillna(
            df[numeric_cols]
            .median()
        )
    )

    categorical_cols = (
        df.select_dtypes(
            exclude=np.number
        ).columns
    )

    df[categorical_cols] = (
        df[categorical_cols]
        .fillna("unknown")
    )

    return df


def preprocess_data(filepath):
    """
    Complete preprocessing pipeline
    """

    df = load_data(
        filepath
    )

    df = process_timestamp(
        df
    )

    df = handle_missing_values(
        df
    )

    return df


if __name__ == "__main__":

    df = preprocess_data(
        "data/raw/charging_logs.csv"
    )

    print(
        df.head()
    )

    print(
        df.shape
    )