
"""
Sensor Data Quality Analysis
Aeron Systems - AI Research Engineer Intern Assignment

Checks physical validity of weather sensor measurements.
Original CSV data is never modified.
"""

import argparse

import pandas as pd

from data_exploration.load_data import load_station_data


# Broad physical screening limits.
# These are not station-specific calibration limits.

VALIDATION_RULES = {
    "temp_c": (-90, 60),
    "rh_pct": (0, 100),
    "pressure_hpa": (300, 1100),
    "wind_kmh": (0, None),
    "wind_dir_deg": (0, 360),
    "rain_mm": (0, None),
    "ghi_wm2": (0, None),
}


def check_sensor_values(station_id, df):
    """Check weather measurements against broad physical limits."""

    print("\n" + "=" * 65)
    print(f"SENSOR DATA QUALITY ANALYSIS: {station_id}")
    print("=" * 65)

    results = []

    for column, limits in VALIDATION_RULES.items():

        lower_limit, upper_limit = limits

        # Start with no invalid values.
        invalid_mask = pd.Series(False, index=df.index)

        # Check lower limit if one is defined.
        if lower_limit is not None:
            invalid_mask |= df[column] < lower_limit

        # Check upper limit if one is defined.
        if upper_limit is not None:
            invalid_mask |= df[column] > upper_limit

        invalid_count = int(invalid_mask.sum())

        print(f"\nVariable: {column}")
        print(f"Minimum observed: {df[column].min()}")
        print(f"Maximum observed: {df[column].max()}")
        print(f"Physically invalid readings: {invalid_count}")

        if invalid_count > 0:
            print("Examples of invalid readings:")
            print(
                df.loc[invalid_mask, ["timestamp_utc", column]]
                .head(5)
                .to_string(index=False)
            )

        results.append({
            "station_id": station_id,
            "variable": column,
            "invalid_readings": invalid_count,
        })

    return results


def main():
    parser = argparse.ArgumentParser(
        description="Check weather sensor measurement quality."
    )

    parser.add_argument(
        "data_folder",
        help="Path to the extracted Aeron dataset folder."
    )

    args = parser.parse_args()

    station_data = load_station_data(args.data_folder)

    all_results = []

    for station_id, df in station_data.items():
        station_results = check_sensor_values(station_id, df)
        all_results.extend(station_results)

    summary = pd.DataFrame(all_results)

    print("\n" + "=" * 65)
    print("OVERALL SENSOR QUALITY SUMMARY")
    print("=" * 65)

    print(
        summary.pivot(
            index="station_id",
            columns="variable",
            values="invalid_readings"
        ).to_string()
    )

    print("\nSensor data quality analysis completed successfully!")


if __name__ == "__main__":
    main()
