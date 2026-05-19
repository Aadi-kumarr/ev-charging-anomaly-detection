import argparse
import pandas as pd
import numpy as np
import joblib

from src.preprocessing import (
    process_timestamp,
    handle_missing_values
)

from src.feature_engineering import (
    engineer_features
)

from src.train import (
    select_features
)


def predict(
        input_file,
        output_file
):

    df = pd.read_csv(
        input_file
    )


    df = process_timestamp(
        df
    )


    df = handle_missing_values(
        df
    )


    df = engineer_features(
        df
    )


    X = select_features(
        df
    )


    model = joblib.load(
        "models/isolation_forest.pkl"
    )


    predictions = (
        model.predict(X)
    )


    predictions = np.where(
        predictions==-1,
        1,
        0
    )


    df["is_anomaly"] = (
        predictions
    )


    df.to_csv(

        output_file,

        index=False

    )


    print(

        f"Saved predictions to {output_file}"

    )



if __name__=="__main__":

    parser = argparse.ArgumentParser()


    parser.add_argument(

        "--input",

        required=True

    )


    parser.add_argument(

        "--output",

        required=True

    )


    args = parser.parse_args()


    predict(

        args.input,

        args.output

    )