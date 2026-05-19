import pandas as pd
import numpy as np

import joblib

from sklearn.ensemble import IsolationForest

from src.preprocessing import preprocess_data
from src.feature_engineering import engineer_features

def load_pipeline_data():

    df = preprocess_data(
        "data/raw/charging_logs.csv"
    )


    df = engineer_features(
        df
    )


    return df

def select_features(df):

    features = [

        "voltage",
        "current",
        "power_kw",
        "temperature_c",

        "duration_sec",

        "energy_kwh",

        "hour",

        "weekday",

        "energy_per_sec",

        "power_temp_ratio",

        "voltage_station_zscore"

    ]


    X = df[features]


    return X

def train_model(X):

    model = IsolationForest(

        contamination=0.01,

        random_state=42,

        n_estimators=100

    )


    model.fit(X)


    return model


def predict_anomalies(
        model,
        X
):

    predictions = model.predict(X)


    predictions = np.where(
        predictions == -1,
        1,
        0
    )


    return predictions

def save_model(model):

    joblib.dump(

        model,

        "models/isolation_forest.pkl"

    )


    print(
        "Model saved"
    )

if __name__ == "__main__":

    df = load_pipeline_data()


    X = select_features(
        df
    )


    model = train_model(
        X
    )


    predictions = predict_anomalies(

        model,

        X

    )


    df["is_anomaly"] = (
        predictions
    )


    save_model(
        model
    )


    anomaly_counts = (

        df["is_anomaly"]

        .value_counts()

    )


    print(

        "\nAnomaly summary:\n"

    )

    print(

        anomaly_counts

    )


    anomaly_rate = (

        anomaly_counts[1]

        /

        len(df)

    )


    print(

        f"\nAnomaly rate: {anomaly_rate:.2%}"

    )