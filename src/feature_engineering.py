import pandas as pd
import numpy as np

from src.preprocessing import preprocess_data
def add_energy_rate(df):
    """
    Energy delivered per second
    """

    df["energy_per_sec"] = (
        df["energy_kwh"]
        /
        (
            df["duration_sec"]
            + 1e-6
        )
    )

    return df


def add_power_temp_ratio(df):
    """
    Relationship between power and temperature
    """

    df["power_temp_ratio"] = (
        df["power_kw"]
        /
        (
            df["temperature_c"]
            + 1e-6
        )
    )

    return df

def add_station_voltage_zscore(df):

    station_mean = (
        df.groupby(
            "station_id"
        )["voltage"]
        .transform("mean")
    )


    station_std = (
        df.groupby(
            "station_id"
        )["voltage"]
        .transform("std")
    )


    df["voltage_station_zscore"] = (

        (
            df["voltage"]
            -
            station_mean
        )

        /

        (
            station_std
            +
            1e-6
        )

    )


    return df

def engineer_features(df):

    df = add_energy_rate(df)

    df = add_power_temp_ratio(df)

    df = add_station_voltage_zscore(df)

    return df

if __name__ == "__main__":

    df = preprocess_data(
        "data/raw/charging_logs.csv"
    )


    df = engineer_features(
        df
    )


    df.to_csv(

        "data/processed/engineered_features.csv",

        index=False

    )


    print(

        "Saved engineered features"

    )


    print(

        df.shape

    )