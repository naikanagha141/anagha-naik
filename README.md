# anagha-naik
Anagha Naik
naikanagha141@gmail.com
Video: To be added before final submission
Run: python checker.py "<data_pack_folder>"

# Aeron Systems – AI Research Engineer Intern Assignment

## Project Overview

This project focuses on analysing weather data collected from eight school and community weather stations over a six-week period.

The objective is to assess the reliability of weather observations, identify potential data quality issues, and provide evidence-based recommendations for network health and maintenance prioritisation.

## Assignment Objectives

1. Explore and understand the weather station dataset.
2. Identify missing, duplicate, inconsistent and anomalous observations.
3. Analyse GPS records and maintenance logs.
4. Develop a reusable data quality checker.
5. Generate a network health report.
6. Document engineering decisions, assumptions and limitations.

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Git and GitHub

## Project Status

3. Dataset Overview

The provided dataset contains observations from eight weather stations.

Each station dataset contains the following parameters:

Column

Description

timestamp_utc

Observation timestamp in UTC

temp_c

Temperature in Celsius

rh_pct

Relative humidity

pressure_hpa

Atmospheric pressure

wind_kmh

Wind speed

wind_dir_deg

Wind direction

rain_mm

Rainfall

ghi_wm2

Global horizontal irradiance

The original dataset is maintained locally and is not uploaded to this repository.

4. Project Structure

anagha-naik/
│
├── data_exploration/
│   ├── load_data.py
│   └── basic_analysis.py
│
├── .gitignore
├── README.md
└── requirements.txt

5. Development Progress

Milestone 1 – Project Setup

Created the GitHub repository.

Configured the local development environment.

Added Git ignore rules to prevent unnecessary files and datasets from being uploaded.

Milestone 2 – Python Environment Setup

Created a Python virtual environment.

Installed and verified Pandas, NumPy and Matplotlib.

Added project dependencies to requirements.txt.

Milestone 3 – Weather Station Data Loading

Developed a reusable Python module to load station CSV files.

Implemented dynamic file discovery.

Loaded all eight station datasets successfully.

Inspected dataset dimensions and column names.

Milestone 4 – Basic Data Quality Analysis

Implemented initial exploratory data analysis covering:

Data type inspection.

Missing-value detection.

Duplicate row detection.

Duplicate timestamp detection.

Statistical summaries of numerical parameters.

Station-wise data quality comparison.

### Milestone 05 – Timestamp Integrity Analysis

Implemented `data_exploration/timestamp_analysis.py` to investigate timestamp quality across all eight weather stations.

**Checks performed:**
- Invalid timestamp detection
- Duplicate timestamp and duplicate row detection
- Chronological ordering and backward transition detection
- Recording interval consistency (expected interval: 10 minutes)
- Missing expected observations
- Largest recording gaps

**Key findings:**

- **S01–S05 and S07:** No timestamp integrity issues detected.
- **S06:** 36 repeated timestamp occurrences, one backward transition, and 36 missing expected timestamps. Some repeated timestamps contain different weather measurements.
- **S08:** 144 duplicate rows, 144 repeated timestamp occurrences, 214 missing expected timestamps, one irregular interval, and one backward transition. The largest recording gap was 1 day, 11 hours, and 50 minutes.

**Outcome:** Timestamp integrity checks completed successfully for all eight stations. S06 and S08 require further investigation before any data correction or removal is performed.

### Milestone 06 – Physical Sensor Data Quality Analysis

Implemented `data_exploration/sensor_quality.py` to validate weather measurements against broad physical screening limits.

**Variables checked:**
- Temperature
- Relative humidity
- Atmospheric pressure
- Wind speed
- Wind direction
- Rainfall
- Global horizontal irradiance (GHI)

**Key findings:**

- **S03 – Temperature:** 2 readings of 85°C detected, on March 12 and April 8.
- **S05 – Relative humidity:** 451 readings exceeded 100%, with values reaching 105%. These occurred between March 7 and March 11, 2025.
- **Other stations and variables:** No violations detected under the initial screening rules.

**Maintenance correlation:**

The S05 humidity anomaly corresponds with the March 10 volunteer maintenance note reporting unusually persistent 100% humidity readings.

**Outcome:** Physical range validation completed for all eight stations. Detected anomalies were flagged for further investigation; no original measurements were modified or deleted.

**Note:** The validation limits are broad screening thresholds, not station-specific calibration specifications.

## Milestone 7: Statistical Anomaly Detection

Implemented `data_exploration/anomaly_detection.py` to identify unusual weather sensor readings using two statistical methods.

### Methods

**1. Interquartile Range (IQR) Outlier Detection**
- Calculates Q1, Q3, and IQR for each selected sensor variable.
- Flags readings below `Q1 - 1.5 × IQR` or above `Q3 + 1.5 × IQR`.
- Helps identify unusually high or low measurements.

**2. Sudden-Change Detection**
- Sorts observations by timestamp and keeps the first record for duplicate timestamps.
- Compares consecutive readings separated by exactly 10 minutes.
- Calculates absolute changes between consecutive measurements.
- Uses an IQR-based threshold to identify unusually large changes.

Both methods analyze temperature, relative humidity, atmospheric pressure, wind speed, and solar radiation. Wind direction is excluded because it is circular, and rainfall is excluded because its distribution contains many zeros.

### Key Findings

- **S03 temperature:** IQR analysis identifies unusual temperature values, including readings of -40°C and 85°C. The 85°C readings also violate the physical screening limit.
- **S05 humidity:** The station contains 451 readings above 100% relative humidity. However, the standard IQR method does not flag them because the abnormal values form a persistent pattern that affects the distribution.
- **March 14 pressure event:** All eight stations show substantial pressure decreases over the same period. This shared pattern may indicate a regional atmospheric event, but external verification is required.
- **Wind speed:** IQR analysis flags numerous high wind-speed readings across stations. These are statistical anomalies, not automatically sensor errors.
- **Solar radiation:** All stations record positive GHI values at 23:50 UTC on March 1. Station coordinates and timezone context are required to determine whether this is expected daylight behavior.
- **Sudden changes:** The method identifies many abrupt changes across sensor variables. These results require careful interpretation because natural weather variation can also produce large changes.

### Limitations

- IQR does not account for time of day, seasonal patterns, or weather conditions.
- Persistent sensor faults may not be detected by IQR.
- Sudden-change thresholds can flag legitimate weather variation.
- Duplicate timestamps are handled by keeping the first observation for sudden-change analysis; conflicting duplicate readings are investigated separately in the timestamp-integrity module.
- Statistical anomalies should not be treated as confirmed sensor failures without additional evidence.

### Run

```bash
python -m data_exploration.anomaly_detection "<data_pack_folder>"
```
## Milestone 8: Weather Data Visualization

Implemented `data_exploration/visualizations.py` to generate visual representations of weather data from all eight stations.

### Visualizations Generated

1. **Temperature Trends:** Compares temperature variations across all stations and highlights unusual readings.
2. **Humidity Trends:** Displays relative humidity patterns with a 100% reference threshold, highlighting persistent abnormal readings at S05.
3. **Atmospheric Pressure Trends:** Compares pressure variations and highlights a shared decrease around March 14.
4. **Wind Speed Trends:** Shows wind-speed fluctuations and unusually high readings across stations.
5. **Solar Radiation Trends:** Displays daily solar radiation cycles and compares GHI readings across stations.

### Visualization Improvements

- Used Matplotlib to generate clear time-series graphs.
- Sorted observations chronologically before plotting.
- Removed duplicate timestamps for visualization.
- Added line breaks across missing intervals longer than 10 minutes to avoid misleading connections.
- Saved generated graphs as PNG files in the local `outputs/` directory.

### Key Findings

- S03 contains unusual temperature readings, including 85°C and -40°C.
- S05 records persistent relative humidity values above 100%.
- All stations show a pressure decrease around March 14.
- Wind speeds show frequent fluctuations and occasional high peaks.
- Solar radiation follows repeated daily cycles across stations.

### Run

```bash
python -m data_exploration.visualizations "<data_folder>"
```

### Output

The script generates five PNG visualizations in the `outputs/` directory. These generated files are excluded from Git using `.gitignore`.

6. Initial Findings

The initial analysis identified the following observations:

Station

Observation

S06

36 duplicate timestamp occurrences

S08

144 duplicate rows and 144 duplicate timestamp occurrences

S08

Lower record count compared with other stations

S03

Unusually high maximum temperature of 85°C

S05

Relative humidity reaches 105%

S04

Maximum rainfall reading of 11.2 mm

All eight stations were found to have zero missing cells in the initial analysis.

These observations require further investigation before being classified as confirmed sensor faults or data errors.

7. Upcoming Work

Timestamp integrity and recording interval analysis.

Investigation of duplicate records and missing time intervals.

Sensor anomaly detection.

GPS data analysis.

Maintenance log investigation.

Data visualisation and reporting.

Development of the final data quality analysis solution.

8. Development Approach

The project is being developed incrementally.

Each development milestone is tested against the original dataset, documented, and committed separately to GitHub to maintain a transparent development history.

## Data Privacy

The original assignment dataset is maintained locally and will not be committed to this public repository.