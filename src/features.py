
import numpy as np
import pandas as pd

def build_features(df, freq_counts):
    df = df.copy()

    # Join restaurant information
    restaurants = pd.read_csv("data/restaurants.csv")
    df = df.merge(
        restaurants,
        on="restaurant_id",
        how="left",
        validate="many_to_one"
    )

    # Extract time features
    df["order_ts"] = pd.to_datetime(df["order_ts"])
    df["order_hour"] = df["order_ts"].dt.hour
    df["is_peak_hour"] = df["order_hour"].between(19, 21).astype(int)

    # Cyclical encoding of hour
    df["hour_sin"] = np.sin(2 * np.pi * df["order_hour"] / 24)
    df["hour_cos"] = np.cos(2 * np.pi * df["order_hour"] / 24)

    # Restaurant frequency encoding; unseen restaurants get zero
    df["restaurant_frequency"] = (
        df["restaurant_id"].map(freq_counts).fillna(0)
    )

    # Distance and rain interaction
    rain_indicator = df["weather"].astype(str).str.lower().isin(
        ["rain", "heavy_rain"]
    ).astype(int)
    df["distance_rain_interaction"] = (
        df["distance_km"] * rain_indicator
    )

    # Distance band
    df["distance_band"] = pd.cut(
        df["distance_km"],
        bins=[-np.inf, 2, 5, 10, np.inf],
        labels=["short", "medium", "long", "very_long"]
    ).astype("object")

    return df
