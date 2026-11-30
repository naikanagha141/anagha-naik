# DECISIONS.md

## 1. Technician visit: S05 – Eastside Rec Centre

I would send the technician to **S05 to inspect and calibrate the humidity sensor**. It recorded 451 relative-humidity readings above 100% between 7 and 11 March 2025, reaching 105%. The issue persisted over several days rather than appearing as a single spike. The maintenance log also mentions that volunteers reported persistent 100% humidity readings in sunny weather on 10 March.

My second choice would be **S02**, where the pressure board was replaced on 21 March without calibration. Pressure increased by 6.5 hPa in ten minutes and remained at a higher level. However, S05 has a more sustained and clearly invalid measurement problem, making it my first priority.

## 2. Least certain decision: S04 rainfall readings

My least certain decision is to exclude three rainfall readings at S04 on 2 April at 16:10, 16:20 and 16:30 UTC. They were 11.0, 11.2 and 11.2 mm. The other seven stations recorded no rainfall around that time. S04 also showed no corresponding humidity increase, temperature decrease or solar-radiation reduction. The maintenance log mentions that leaves were removed from the rain gauge funnel on the same day.

These observations suggest a possible rain-gauge artefact. However, a highly localized shower cannot be ruled out. I would inspect the gauge, check local weather radar or nearby observations, and review maintenance evidence before making a final decision.

## 3. Examples of where AI analysis was misleading

**Example 1 – Statistical outliers:** Initial statistical analysis identified many sudden changes and IQR outliers. I realised that these were not automatically sensor faults. Weather naturally changes, and a common pressure change across several stations could indicate a regional weather event. I therefore compared stations and checked maintenance records before deciding whether to flag a reading.

**Example 2 – Sustained humidity problem:** The IQR method did not identify S05's humidity readings as outliers, even though 451 readings exceeded 100%. I noticed this limitation by checking the physical limits and examining the readings over time. This showed why statistical methods must be combined with physical validation and context.

## 4. Scaling the system to 500 stations

For 500 stations, I would make the checker configuration-driven, with station metadata, sensor-specific physical limits and expected recording intervals stored separately from the code. I would use vectorised processing and batch execution to handle larger datasets efficiently.

I would add automated monitoring, structured logs, centralised storage and a dashboard showing station health and high-priority problems. I would remove repeated manual station-by-station analysis and one-off plotting from the main pipeline.

I would not automatically correct readings without calibration evidence or exclude uncertain measurements solely because a statistical rule identifies them. Important decisions should remain reviewable by a human.

## 5. Estimated solar-noon time at S04 on 20 March 2025

S04 is located at approximately **39.754° N, 105.146° W**.

Solar noon occurs when the Sun reaches its highest point in the sky. Using the longitude correction:

- Longitude correction = 105.146 × 4 minutes = 420.584 minutes.
- This is approximately 7 hours and 35 seconds.
- 12:00 UTC + 7 hours 35 seconds gives approximately 19:00:35 UTC.
- Around 20 March, the equation of time is approximately −7 minutes. Applying this correction gives an estimated solar noon of approximately **19:08 UTC**.

This estimate is useful for checking whether the station's solar-radiation readings show a reasonable daily peak around the expected time. It is an approximate manual estimate, not a substitute for a precise solar-position calculation.