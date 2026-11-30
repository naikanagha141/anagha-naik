Anagha Naik  
naikanagha141@gmail.com  
Video: https://drive.google.com/file/d/1ypdOPzbOOzIN3bYA2eUp7A-LU2snSq1Z/view?usp=sharing  
Run: `python checker.py "<data_pack_folder>"`

# Weather Station Data Quality Checker

## 1. Project Overview

A Python-based data quality assessment tool developed as part of the Aeron Systems AI Research Engineer Intern assignment.

The project analyses six weeks of weather observations collected from eight school and community weather stations. Its objective is to assess data reliability, identify potential sensor and data-quality issues, investigate GPS records and maintenance logs, and provide evidence-based recommendations for network health and maintenance prioritisation.

## 2. Assignment Objectives

1. Explore and understand the weather station dataset.
2. Identify missing, duplicate, inconsistent and anomalous observations.
3. Analyse GPS records and maintenance logs.
4. Develop a reusable data quality checker.
5. Generate a network health report.
6. Document engineering decisions, assumptions and limitations.

## 3. Technology Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib
- **Version Control:** Git and GitHub

## 4. Dataset Overview

The provided dataset contains observations from eight weather stations recorded at 10-minute intervals over six weeks.

Each station dataset contains the following parameters:

| Column | Description |
|---|---|
| `timestamp_utc` | Observation timestamp in UTC |
| `temp_c` | Temperature in Celsius |
| `rh_pct` | Relative humidity |
| `pressure_hpa` | Atmospheric pressure |
| `wind_kmh` | Wind speed |
| `wind_dir_deg` | Wind direction |
| `rain_mm` | Rainfall |
| `ghi_wm2` | Global horizontal irradiance |

The original dataset, including weather CSV files, GPS records and maintenance information, is maintained locally and is intentionally excluded from this public repository.

## 5. Project Structure

```text
anagha-naik/
│
├── checker.py
├── flags.csv
├── report.html
├── DECISIONS.md
├── HOW_TO_RUN.md
├── README.md
├── requirements.txt
├── .gitignore
│
├── data_exploration/
│   ├── load_data.py
│   ├── basic_analysis.py
│   ├── timestamp_analysis.py
│   ├── sensor_quality.py
│   ├── anomaly_detection.py
│   └── visualizations.py
│
└── ai_logs/
```

Generated visualizations are stored locally in the ignored `outputs/` directory.

## 6. Development and Analysis Milestones

### Milestone 1 – Project and Environment Setup

- Created the GitHub repository and configured the local development environment.
- Created a Python virtual environment.
- Installed and verified Pandas, NumPy and Matplotlib.
- Added project dependencies to `requirements.txt`.
- Configured `.gitignore` to prevent datasets, virtual environments and generated outputs from being uploaded.

### Milestone 2 – Weather Station Data Loading

Implemented `data_exploration/load_data.py`.

- Added dynamic discovery of station CSV files.
- Loaded all eight station datasets successfully.
- Inspected dataset dimensions and column names.

### Milestone 3 – Basic Data Quality Analysis

Implemented `data_exploration/basic_analysis.py`.

Analysis included:

- Data type inspection.
- Missing-value detection.
- Duplicate row and timestamp detection.
- Statistical summaries of numerical parameters.
- Station-wise data quality comparison.

### Milestone 4 – Timestamp Integrity Analysis

Implemented `data_exploration/timestamp_analysis.py`.

**Checks performed:**
- Invalid timestamp detection.
- Duplicate timestamp and duplicate row detection.
- Chronological ordering and backwards transition detection.
- Recording interval consistency (expected interval: 10 minutes).
- Missing expected observations and largest recording gaps.

**Key findings:**
- S06 contained 36 repeated timestamp occurrences, including conflicting observations, and one backwards timestamp transition.
- S08 contained 144 exact duplicate groups, 214 missing expected observations and one backwards timestamp transition.
- The largest identified S08 recording gap was 1 day, 11 hours and 50 minutes.

### Milestone 5 – Physical Sensor Data Quality Analysis

Implemented `data_exploration/sensor_quality.py` to validate weather measurements against broad physical screening limits.

**Variables checked:**
- Temperature
- Relative humidity
- Atmospheric pressure
- Wind speed and direction
- Rainfall
- Global horizontal irradiance (GHI)

**Key findings:**
- **S03:** Two temperature readings reached 85°C, on March 12 and April 8.
- **S05:** 451 relative-humidity readings exceeded 100%, reaching 105%, between March 7 and March 11.
- The S05 humidity issue corresponds with the March 10 maintenance note reporting persistent 100% humidity readings.

**Note:** These are broad screening limits, not station-specific calibration specifications. Original measurements were not modified or deleted during exploratory analysis.

### Milestone 6 – Statistical Anomaly Detection

Implemented `data_exploration/anomaly_detection.py` using two methods.

**1. Interquartile Range (IQR) Detection**
- Calculates Q1, Q3 and IQR.
- Identifies values below `Q1 - 1.5 × IQR` or above `Q3 + 1.5 × IQR`.

**2. Sudden-Change Detection**
- Sorts observations chronologically.
- Keeps the first record for duplicate timestamps during this analysis.
- Compares consecutive observations separated by exactly 10 minutes.
- Uses an IQR-based threshold to identify unusually large changes.

Both methods analyse temperature, relative humidity, atmospheric pressure, wind speed and solar radiation. Wind direction is excluded because it is circular, while rainfall is excluded because its distribution contains many zeros.

**Key findings:**
- S03 contains unusual temperature values, including -40°C and 85°C.
- S05's persistent humidity readings above 100% were not detected by standard IQR analysis, demonstrating a limitation of statistical outlier detection.
- All eight stations show a substantial pressure decrease around March 14, potentially indicating a regional atmospheric event.
- Numerous sudden changes and wind-speed outliers require contextual interpretation rather than automatic classification as sensor faults.

**Limitations:**
- IQR does not account for time of day, seasonal patterns or weather conditions.
- Persistent sensor faults may not be detected by statistical methods.
- Sudden-change thresholds can identify legitimate weather variation.
- Statistical anomalies require additional evidence before being treated as confirmed sensor failures.

### Milestone 7 – Weather Data Visualization

Implemented `data_exploration/visualizations.py` using Matplotlib.

**Five visualizations generated:**
1. Temperature trends across all stations.
2. Relative-humidity trends with a 100% reference threshold.
3. Atmospheric pressure trends.
4. Wind-speed variations.
5. Solar-radiation trends and daily cycles.

**Improvements implemented:**
- Chronological sorting before plotting.
- Duplicate timestamp removal for visualization.
- Line breaks across missing intervals longer than 10 minutes to avoid misleading connections.
- PNG output generation in the local `outputs/` directory.

### Milestone 8 – GPS and Maintenance Investigation

Analysed GPS NMEA records, station reference coordinates and maintenance logs.

**Key findings:**
- **S05:** GPS latitude differs from the station reference by approximately 20.45 km, while its longitude and altitude are consistent. This requires metadata or GPS configuration verification.
- **S02:** A 6.5 hPa pressure shift occurred after the pressure board replacement on March 21, which was not followed by calibration.
- **S04:** Three isolated rainfall readings of 11.0–11.2 mm occurred on April 2. These are provisionally treated as gauge artefacts, although a localized shower cannot be ruled out.
- **S07:** Wind measurements became unusually low after different-brand anemometer cups were installed on March 26.
- Other maintenance events were compared with station readings and cross-station patterns to avoid treating normal weather variation as a sensor fault.

### Milestone 9 – Automated Data Quality Checker

Implemented `checker.py` as the main reusable command-line data quality checker.

**Implemented checks:**
1. Invalid and missing timestamps.
2. Conflicting duplicate timestamps.
3. Completely duplicated weather observations.
4. Missing expected observations and recording gaps.
5. Physical sensor limit violations.
6. Backwards timestamp sequences.
7. Evidence-based investigation checks for identified station issues.

The checker accepts a data pack folder as a command-line argument and generates `flags.csv` in the current working directory.

**Final findings for the supplied dataset:**

| Station | Issue | Flags |
|---|---|---:|
| S02 | Pressure shift after board replacement | 1 |
| S03 | Readings outside physical limits | 2 |
| S04 | Suspicious isolated rainfall readings | 3 |
| S05 | GPS latitude mismatch | 1 |
| S05 | Relative humidity above 100% | 451 |
| S06 | Conflicting duplicate timestamps | 36 |
| S06 | Backwards timestamp transition | 1 |
| S07 | Wind level change after anemometer replacement | 1 |
| S08 | Completely duplicated observations | 144 |
| S08 | Missing observation intervals | 1 |
| S08 | Backwards timestamp transition | 1 |
| **Total** | **Generated quality flags** | **642** |

**Important:** The general validation checks are reusable for other data packs of the same format. The additional investigation rules reflect evidence from the supplied assignment dataset.

## 7. Final Deliverables

| File | Purpose |
|---|---|
| `checker.py` | Main automated data quality checker |
| `flags.csv` | Detected issues, recommended actions and investigation notes |
| `report.html` | Printable spring 2025 network health report |
| `DECISIONS.md` | Engineering decisions, uncertainties, AI analysis reflection and scaling approach |
| `HOW_TO_RUN.md` | Environment setup, dependencies and execution instructions |
| `ai_logs/` | AI conversation logs documenting the development process |

## 8. Network Health Recommendations

- Prioritise a technician visit to S05 to inspect and calibrate its humidity sensor.
- Verify S02 pressure sensor calibration following the board replacement.
- Investigate the S04 rainfall gauge readings.
- Verify S05 GPS reference metadata.
- Review S06 timestamp conflicts and logger behaviour.
- Verify S07 anemometer performance after the cup replacement.
- Preserve S08's missing-data interval and remove extra duplicate copies rather than inventing replacement observations.

Data suitability should be assessed by station and measurement channel rather than rejecting an entire station.

## 9. Limitations and Development Approach

- Physical limits are broad screening thresholds, not manufacturer calibration specifications.
- Statistical anomalies do not independently prove sensor failure.
- Uncertain measurements are retained with warnings where appropriate instead of applying unsupported corrections.
- Missing weather observations are not reconstructed automatically.
- GPS inconsistencies require verification against reliable station metadata.

The project was developed incrementally. Each major milestone was tested against the supplied dataset, documented and committed separately to GitHub to maintain a transparent development history.

## 10. Data Privacy

The original assignment dataset is maintained locally and is not committed to this public repository.