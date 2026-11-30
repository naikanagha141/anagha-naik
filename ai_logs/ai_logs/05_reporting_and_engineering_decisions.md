# 05 – Reporting and Engineering Decisions

## Network health reporting
A printable A4 HTML report was prepared as `report.html`. It summarises station-level findings, channel-specific data suitability, technician prioritisation and limitations. The browser print preview was checked to fit within two pages.

Data suitability was assessed by station and measurement channel rather than rejecting entire stations:
- S01: no major automated violations identified.
- S02: retain measurements with a pressure warning after the uncalibrated board replacement.
- S03: exclude the two 85°C readings; consider other channels with routine validation.
- S04: provisionally exclude the three suspicious rainfall readings; other channels remain usable.
- S05: exclude humidity readings above 100%; other weather channels can be considered. Verify GPS metadata separately.
- S06: resolve duplicate and timestamp-order issues before calculating summaries.
- S07: use non-wind channels normally; treat post-replacement wind cautiously.
- S08: remove extra duplicate copies and preserve the missing-data gap.

## Technician recommendation
S05 was prioritised because its humidity issue was sustained, exceeded the physical maximum, and was supported by the maintenance note. S02 was considered a secondary priority because its pressure board had been replaced without calibration and a 6.5 hPa shift followed.

## Least-certain decision
The S04 rainfall spike was treated provisionally as an artefact. Evidence included three consecutive high readings, no corresponding readings at the other stations and no clear supporting meteorological signature in other channels. A localized shower remained a possible alternative. Independent gauge inspection or external weather evidence would help settle the question.

## AI-assisted analysis reflection
The project involved checking AI-assisted analytical approaches against actual data and cross-station evidence. Two important lessons were:
- IQR outlier detection did not identify the sustained S05 humidity issue, so a direct physical-limit check and maintenance context were necessary.
- Large numbers of statistical sudden changes could not be treated as confirmed faults; shared station behaviour and weather context had to be considered.

## Scaling considerations
For a larger network, checks should become configuration-driven using station metadata, sensor specifications and expected recording intervals. Processing should be vectorised and automated, with centralised storage, monitoring and station-level summaries. Routine validation can be automated, but uncertain corrections or exclusions should remain subject to human review and calibration evidence.

## Solar-noon estimate
For S04 at longitude 105.146° W, the longitude correction is approximately 4 minutes per degree:
105.146 × 4 = 420.584 minutes, or about 7 hours 0 minutes 35 seconds west of Greenwich. Adding the equation-of-time adjustment near the date gives an estimated solar noon of approximately 19:08 UTC on 20 March 2025. This is an estimate, not a measured irradiance peak.

## Limitations
- Broad physical limits are screening thresholds, not manufacturer calibration specifications.
- A statistical anomaly does not by itself prove sensor failure.
- Uncertain data were retained with warnings when evidence did not justify correction.
- Missing observations were not reconstructed with invented values.
