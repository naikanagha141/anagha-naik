# 02 – Timestamp, Sensor and Statistical Analysis

## Timestamp integrity
The timestamp investigation checked parsing, duplicates, chronological order, expected recording intervals and missing observations.

Findings for the supplied pack:
- S06 had 36 repeated timestamp occurrences involving conflicting observations and one backwards timestamp transition.
- S08 had 144 exact duplicate groups, 214 missing expected observations and one backwards timestamp transition.
- The S08 gap was investigated against the maintenance note about the station disappearing from the website and a SIM data-plan top-up. The note is context, not proof that the logger itself stopped recording.

## Physical sensor screening
Broad screening limits were applied to temperature, relative humidity, pressure, wind speed, wind direction, rainfall and global horizontal irradiance. These are screening bounds, not manufacturer calibration specifications.

Findings:
- S03 had two temperature readings of 85°C: 2025-03-12 03:40 and 2025-04-08 09:50 UTC.
- S05 had 451 relative-humidity readings above 100%, with a maximum of 105%, concentrated from March 7 to March 11.
- Other station-variable pairs did not show readings outside the broad screening limits.

## Statistical anomaly detection
Two exploratory methods were used:
1. Interquartile Range (IQR) outlier detection.
2. Sudden-change detection between consecutive readings.

Wind direction was not included in ordinary IQR analysis because it is circular. Rainfall was excluded because its distribution is zero-inflated.

Interpretation:
- Statistical outliers are not automatically sensor faults.
- Whole-period IQR limits do not account for time-of-day or weather patterns.
- The persistent S05 humidity fault was missed by IQR even though the physical-limit check detected it.
- Cross-station pressure changes around March 14 suggested a possible regional event rather than eight independent sensor faults.
- Sudden-change counts were sensitive and needed contextual interpretation.

## Visualization
Five time-series plots were generated for temperature, humidity, pressure, wind speed and solar radiation. Before plotting, records were sorted, duplicate timestamps were removed for visualization, and gaps longer than the expected interval were represented as line breaks to avoid implying continuous observations.
