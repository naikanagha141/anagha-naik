
from pathlib import Path
import argparse

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. LOAD WEATHER STATION DATA
# --------------------------------------------------

def load_all_stations(data_folder):
    """Load all station weather CSV files into a dictionary."""

    station_data = {}

    data_path = Path(data_folder)

    # Support both a data pack folder and its data subfolder.
    if (data_path / "data").is_dir():
        data_path = data_path / "data"

    # Load only files such as S01.csv, S02.csv, etc.
    for file_path in sorted(data_path.glob("S[0-9][0-9].csv")):

        station_name = file_path.stem

        df = pd.read_csv(file_path)

        df["timestamp_utc"] = pd.to_datetime(
            df["timestamp_utc"],
            utc=True,
            errors="coerce"
        )

        station_data[station_name] = df

    return station_data


# --------------------------------------------------
# 2. PREPARE DATA FOR VISUALIZATION
# --------------------------------------------------

def prepare_station_for_plot(df, column):
    """
    Sort readings and break plotted lines across
    missing intervals or invalid timestamps.
    """

    plot_df = df[["timestamp_utc", column]].copy()

    # Remove rows with invalid timestamps.
    plot_df = plot_df.dropna(subset=["timestamp_utc"])

    # Sort readings chronologically.
    plot_df = plot_df.sort_values("timestamp_utc")

    # Remove duplicate timestamps for plotting.
    plot_df = plot_df.drop_duplicates(
        subset="timestamp_utc",
        keep="first"
    )

    # Break lines across gaps longer than 10 minutes.
    time_gap = plot_df["timestamp_utc"].diff()

    plot_df.loc[
        time_gap > pd.Timedelta(minutes=10),
        column
    ] = float("nan")

    return plot_df


# --------------------------------------------------
# 3. TEMPERATURE VISUALIZATION
# --------------------------------------------------

def plot_temperature_trends(station_data, output_folder):
    """Plot temperature trends for all weather stations."""

    plt.figure(figsize=(15, 7))

    for station, df in station_data.items():

        plot_df = prepare_station_for_plot(df, "temp_c")

        plt.plot(
            plot_df["timestamp_utc"],
            plot_df["temp_c"],
            label=station,
            linewidth=1
        )

    plt.title("Temperature Trends Across Weather Stations")
    plt.xlabel("Timestamp (UTC)")
    plt.ylabel("Temperature (°C)")
    plt.legend(title="Station")
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    output_path = output_folder / "temperature_trends.png"

    plt.savefig(output_path, dpi=300)
    plt.show()
    plt.close()

    print(f"Temperature graph saved: {output_path}")


# --------------------------------------------------
# 4. HUMIDITY VISUALIZATION
# --------------------------------------------------

def plot_humidity_trends(station_data, output_folder):
    """Plot humidity trends for all weather stations."""

    plt.figure(figsize=(15, 7))

    for station, df in station_data.items():

        plot_df = prepare_station_for_plot(df, "rh_pct")

        plt.plot(
            plot_df["timestamp_utc"],
            plot_df["rh_pct"],
            label=station,
            linewidth=1
        )

    # Physical upper limit for relative humidity.
    plt.axhline(
        y=100,
        color="red",
        linestyle="--",
        label="100% Humidity Limit"
    )

    plt.title("Relative Humidity Trends Across Weather Stations")
    plt.xlabel("Timestamp (UTC)")
    plt.ylabel("Relative Humidity (%)")
    plt.legend(title="Station")
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    output_path = output_folder / "humidity_trends.png"

    plt.savefig(output_path, dpi=300)
    plt.show()
    plt.close()

    print(f"Humidity graph saved: {output_path}")


# --------------------------------------------------
# 5. ATMOSPHERIC PRESSURE VISUALIZATION
# --------------------------------------------------

def plot_pressure_trends(station_data, output_folder):
    """Plot atmospheric pressure trends for all stations."""

    plt.figure(figsize=(15, 7))

    for station, df in station_data.items():

        plot_df = prepare_station_for_plot(df, "pressure_hpa")

        plt.plot(
            plot_df["timestamp_utc"],
            plot_df["pressure_hpa"],
            label=station,
            linewidth=1
        )

    plt.title("Atmospheric Pressure Trends Across Weather Stations")
    plt.xlabel("Timestamp (UTC)")
    plt.ylabel("Atmospheric Pressure (hPa)")
    plt.legend(title="Station")
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    output_path = output_folder / "pressure_trends.png"

    plt.savefig(output_path, dpi=300)
    plt.show()
    plt.close()

    print(f"Pressure graph saved: {output_path}")


# --------------------------------------------------
# 6. WIND SPEED VISUALIZATION
# --------------------------------------------------

def plot_wind_trends(station_data, output_folder):
    """Plot wind speed trends for all stations."""

    plt.figure(figsize=(15, 7))

    for station, df in station_data.items():

        plot_df = prepare_station_for_plot(df, "wind_kmh")

        plt.plot(
            plot_df["timestamp_utc"],
            plot_df["wind_kmh"],
            label=station,
            linewidth=1
        )

    plt.title("Wind Speed Trends Across Weather Stations")
    plt.xlabel("Timestamp (UTC)")
    plt.ylabel("Wind Speed (km/h)")
    plt.legend(title="Station")
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    output_path = output_folder / "wind_speed_trends.png"

    plt.savefig(output_path, dpi=300)
    plt.show()
    plt.close()

    print(f"Wind speed graph saved: {output_path}")


# --------------------------------------------------
# 7. SOLAR RADIATION VISUALIZATION
# --------------------------------------------------

def plot_solar_radiation(station_data, output_folder):
    """Plot solar radiation trends for all stations."""

    plt.figure(figsize=(15, 7))

    for station, df in station_data.items():

        plot_df = prepare_station_for_plot(df, "ghi_wm2")

        plt.plot(
            plot_df["timestamp_utc"],
            plot_df["ghi_wm2"],
            label=station,
            linewidth=1
        )

    plt.title("Solar Radiation Trends Across Weather Stations")
    plt.xlabel("Timestamp (UTC)")
    plt.ylabel("Global Horizontal Irradiance (W/m²)")
    plt.legend(title="Station")
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    output_path = output_folder / "solar_radiation_trends.png"

    plt.savefig(output_path, dpi=300)
    plt.show()
    plt.close()

    print(f"Solar radiation graph saved: {output_path}")


# --------------------------------------------------
# 8. RAINFALL VISUALIZATION
# --------------------------------------------------

def plot_rainfall_trends(station_data, output_folder):
    """Plot rainfall trends for all weather stations."""

    plt.figure(figsize=(15, 7))

    for station, df in station_data.items():

        plot_df = prepare_station_for_plot(df, "rain_mm")

        plt.plot(
            plot_df["timestamp_utc"],
            plot_df["rain_mm"],
            label=station,
            linewidth=1
        )

    plt.title("Rainfall Trends Across Weather Stations")
    plt.xlabel("Timestamp (UTC)")
    plt.ylabel("Rainfall (mm)")
    plt.legend(title="Station")
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()

    output_path = output_folder / "rainfall_trends.png"

    plt.savefig(output_path, dpi=300)
    plt.show()
    plt.close()

    print(f"Rainfall graph saved: {output_path}")


# --------------------------------------------------
# 9. MAIN FUNCTION
# --------------------------------------------------

def main():

    parser = argparse.ArgumentParser(
        description="Visualize weather station data."
    )

    parser.add_argument(
        "data_folder",
        help="Path to the folder containing station CSV files"
    )

    args = parser.parse_args()

    output_folder = Path("outputs")
    output_folder.mkdir(exist_ok=True)

    station_data = load_all_stations(args.data_folder)

    if not station_data:
        print("No station CSV files found in the supplied folder.")
        return

    print(f"Loaded {len(station_data)} weather stations.")

    # Generate all six visualizations.
    plot_temperature_trends(station_data, output_folder)

    plot_humidity_trends(station_data, output_folder)

    plot_pressure_trends(station_data, output_folder)

    plot_wind_trends(station_data, output_folder)

    plot_solar_radiation(station_data, output_folder)

    plot_rainfall_trends(station_data, output_folder)


if __name__ == "__main__":
    main()
