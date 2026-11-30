
"""
Statistical Anomaly Detection
Aeron Systems - AI Research Engineer Intern Assignment

Identifies statistically unusual weather measurements
using IQR and sudden-change detection.
"""

import argparse

import pandas as pd

from data_exploration.load_data import load_station_data


# Continuous variables suitable for ordinary IQR analysis.
# Wind direction is circular data.
# Rainfall is zero-inflated and needs separate analysis.

SENSOR_COLUMNS = [
    "temp_c",
    "rh_pct",
    "pressure_hpa",
    "wind_kmh",
    "ghi_wm2",
]


def detect_iqr_outliers(station_id, df):
    """Detect statistical outliers using the IQR method."""

    print("\n" + "=" * 65)
    print(f"STATISTICAL ANOMALY ANALYSIS: {station_id}")
    print("=" * 65)

    results = []

    for column in SENSOR_COLUMNS:

        values = df[column].dropna()

        # Calculate quartiles.
        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)

        # Calculate interquartile range.
        iqr = q3 - q1

        # Calculate outlier limits.
        lower_limit = q1 - (1.5 * iqr)
        upper_limit = q3 + (1.5 * iqr)

        # Identify statistical outliers.
        outlier_mask = (
            (df[column] < lower_limit)
            | (df[column] > upper_limit)
        )

        outlier_count = int(outlier_mask.sum())

        print(f"\nVariable: {column}")
        print(f"Q1: {q1:.2f}")
        print(f"Q3: {q3:.2f}")
        print(f"IQR: {iqr:.2f}")
        print(f"Lower limit: {lower_limit:.2f}")
        print(f"Upper limit: {upper_limit:.2f}")
        print(f"Statistical outliers: {outlier_count}")

        if outlier_count > 0:
            print("Examples of flagged readings:")

            print(
                df.loc[
                    outlier_mask,
                    ["timestamp_utc", column]
                ].head(5).to_string(index=False)
            )

        results.append({
            "station_id": station_id,
            "variable": column,
            "outlier_count": outlier_count,
        })

    return results


def detect_sudden_changes(station_id, df):
    """Detect unusually large changes between consecutive readings."""

    print("\n" + "=" * 65)
    print(f"SUDDEN CHANGE ANALYSIS: {station_id}")
    print("=" * 65)

    # Work on a copy to preserve the original dataset.
    clean_df = df.copy()

    # Convert timestamps into UTC datetime format.
    clean_df["timestamp_utc"] = pd.to_datetime(
        clean_df["timestamp_utc"],
        utc=True
    )

    # Sort timestamps and remove duplicate timestamps.
    clean_df = (
        clean_df.sort_values("timestamp_utc")
        .drop_duplicates(
            subset="timestamp_utc",
            keep="first"
        )
        .reset_index(drop=True)
    )

    # Check whether consecutive observations are exactly
    # 10 minutes apart.
    time_difference = clean_df["timestamp_utc"].diff()

    consecutive_readings = (
        time_difference == pd.Timedelta(minutes=10)
    )

    results = []

    for column in SENSOR_COLUMNS:

        # Calculate absolute change from previous reading.
        changes = clean_df[column].diff().abs()

        # Ignore changes across missing time intervals.
        valid_changes = changes[consecutive_readings].dropna()

        if valid_changes.empty:
            continue

        # Calculate IQR of consecutive changes.
        q1 = valid_changes.quantile(0.25)
        q3 = valid_changes.quantile(0.75)
        iqr = q3 - q1

        # Calculate upper threshold for sudden changes.
        upper_limit = q3 + (1.5 * iqr)

        # Identify unusually large consecutive changes.
        change_mask = (
            (changes > upper_limit)
            & consecutive_readings
        )

        change_count = int(change_mask.sum())

        print(f"\nVariable: {column}")
        print(f"Normal change Q1: {q1:.2f}")
        print(f"Normal change Q3: {q3:.2f}")
        print(f"IQR: {iqr:.2f}")
        print(f"Maximum change threshold: {upper_limit:.2f}")
        print(f"Unusual sudden changes: {change_count}")

        if change_count > 0:

            flagged = clean_df.loc[
                change_mask,
                ["timestamp_utc", column]
            ].copy()

            flagged["previous_value"] = (
                clean_df[column].shift(1)[change_mask]
            )

            flagged["absolute_change"] = (
                changes[change_mask]
            )

            print("Examples of sudden changes:")

            print(
                flagged.head(5).to_string(index=False)
            )

        results.append({
            "station_id": station_id,
            "variable": column,
            "sudden_change_count": change_count,
        })

    return results


def main():

    parser = argparse.ArgumentParser(
        description="Detect statistical anomalies in weather data."
    )

    parser.add_argument(
        "data_folder",
        help="Path to the extracted Aeron dataset folder."
    )

    args = parser.parse_args()

    # Load all station datasets.
    station_data = load_station_data(args.data_folder)

    all_results = []
    all_sudden_results = []

    # Analyse every station.
    for station_id, df in station_data.items():

        # Method 1: IQR outlier detection.
        station_results = detect_iqr_outliers(
            station_id,
            df
        )

        all_results.extend(station_results)

        # Method 2: Sudden-change detection.
        sudden_results = detect_sudden_changes(
            station_id,
            df
        )

        all_sudden_results.extend(sudden_results)

    # Display overall IQR summary.
    summary = pd.DataFrame(all_results)

    print("\n" + "=" * 65)
    print("OVERALL STATISTICAL ANOMALY SUMMARY")
    print("=" * 65)

    print(
        summary.pivot(
            index="station_id",
            columns="variable",
            values="outlier_count"
        ).to_string()
    )

    # Display overall sudden-change summary.
    sudden_summary = pd.DataFrame(all_sudden_results)

    print("\n" + "=" * 65)
    print("OVERALL SUDDEN CHANGE SUMMARY")
    print("=" * 65)

    print(
        sudden_summary.pivot(
            index="station_id",
            columns="variable",
            values="sudden_change_count"
        ).to_string()
    )

    print("\nStatistical anomaly analysis completed successfully!")


if __name__ == "__main__":
    main()
