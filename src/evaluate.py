import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

import joblib

from src.preprocessing import preprocess_data
from src.feature_engineering import engineer_features
from src.train import select_features

def load_data():

    df = preprocess_data(
        "data/raw/charging_logs.csv"
    )


    df = engineer_features(
        df
    )


    model = joblib.load(
        "models/isolation_forest.pkl"
    )


    return df, model

def predict(df, model):

    X = select_features(df)


    predictions = model.predict(
        X
    )


    predictions = np.where(
        predictions==-1,
        1,
        0
    )


    df["is_anomaly"] = (
        predictions
    )


    return df

def inspect_anomalies(df):

    anomalies = (

        df[
            df["is_anomaly"]
            ==1
        ]

    )


    print(

        anomalies[[
            "voltage",
            "current",

            "power_kw",

            "temperature_c",

            "error_code",

            "message"

        ]]

        .head(10)

    )

def compare_distributions(df):

    plt.figure(
        figsize=(8,5)
    )


    sns.boxplot(

        x="is_anomaly",

        y="power_kw",

        data=df

    )


    plt.title(

        "Power by anomaly"

    )


    plt.savefig(

        "outputs/power_by_anomaly.png",
        bbox_inches="tight"

    )

    plt.show()

def anomaly_summary(df):

    anomalies = (

        df[
            df["is_anomaly"]
            ==
            1
        ]

    )


    print(
        "\nAverage anomaly values:\n"
    )


    print(

        anomalies[[
            "voltage",

            "current",

            "power_kw",

            "temperature_c"

        ]]

        .describe()

    )

if __name__=="__main__":

    df,model = load_data()


    df = predict(
        df,
        model
    )


    inspect_anomalies(
        df
    )

    anomaly_summary(df)

    compare_distributions(
        df
    )