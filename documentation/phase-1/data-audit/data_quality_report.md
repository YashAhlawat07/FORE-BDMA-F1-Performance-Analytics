# Deliverable 3: Data Quality Audit Report (2015–2026)

**Scope:** All 9 filtered CSV files in `project/data/processed/2015-2026/`  
**Evidence Source:** `project/documentation/phase-1/evidence/audit_metrics.json`

---

## 1. Missing Values Audit

No missing values were imputed or deleted. Below is the verified breakdown of missingness across all 9 collections:

### A. Collections with Zero Missing Values
- **`pit_stops`** (9,117 rows, 15 columns): **0 missing values (0.00%)** in every column.

### B. Collections with Structural / Expected Missingness

1. **`races` (256 rows, 47 columns):**
   - **100% Null (256/256) — Discontinued Legacy Sessions:** `preQualifyingDate`, `preQualifyingTime`, `freePractice4Date`, `freePractice4Time`, `qualifying1Date`, `qualifying1Time`, `qualifying2Date`, `qualifying2Time`, `warmingUpDate`, `warmingUpTime`. These session types were abolished prior to 2015.
   - **Sprint Columns (88.28%–98.44% Null):** `sprintQualifyingFormat` (90.62%), `sprintQualifyingDate/Time` (92.97%), `sprintRaceDate/Time` (92.97%), `sprintRaceLaps/Distance` (88.28%), `sprintRaceScheduledLaps/Distance` (98.44%). Expected because Sprint weekends began in 2021 at select rounds.
   - **Session Times & Scheduled Distance (72.27%–91.80% Null):** `time` (72.27%), `freePractice1/2/3Date/Time` (72.27%–79.30%), `qualifyingDate/Time` (72.27%), `scheduledLaps/Distance` (91.80%). *Important:* Scheduled race start times and practice/qualifying session timestamps are sparsely populated in F1DB for older seasons in the 2015–2026 window.

2. **`race_results` (5,207 rows, 34 columns):**
   - `positionNumber` (778 null, **14.94%**), `positionsGained` (778 null, **14.94%**): Exact match to non-classified/non-finishing entries (`DNF`: 714, `DNS`: 43, `DSQ`: 17, `DNP`: 2, `NC`: 2). Meaningful structural nulls—never replace with `0`.
   - `time` / `timeMillis` (2,404 null, **46.17%**): Null for lapped finishers (whose `gapLaps` is populated) and non-finishers.
   - `gap` (1,124 null, **21.59%**), `gapMillis` (2,660 null, **51.09%**), `gapLaps` (3,671 null, **70.50%**), `interval` / `intervalMillis` (2,665 null, **51.18%**): Structural nulls depending on whether the car finished on the lead lap, was lapped, won (`gap` null), or retired.
   - `points` (2,647 null, **50.84%**): Null when a driver scored 0 points (finished outside top 10 or retired). *Note:* In MongoDB queries, treat null `points` as `0` only during sum aggregations (`$ifNull: ["$points", 0]`), not in the raw stored document.
   - `timePenalty` / `timePenaltyMillis` (4,963 null, **95.31%**): Populated only when a post-race or in-race time penalty was applied.
   - `reasonRetired` (4,330 null, **83.16%**): Populated only for retirements/non-finishes.
   - `qualificationPositionNumber` (96 null, **1.84%**), `gridPositionNumber` (147 null, **2.82%**): Null when a driver failed to set a qualifying time, started from the pit lane, or did not start (`DNS`/`DNP`).
   - `pitStops` (20 null, **0.38%**), `fastestLap` (20 null, **0.38%**), `driverOfTheDay` (400 null, **7.68%**): Minor missingness (e.g., DNS entries or races where Driver of the Day was not recorded).

3. **`qualifying_results` (5,190 rows, 24 columns):**
   - `time` / `timeMillis` (5,190 null, **100.00%**): Expected—modern F1 uses Q1/Q2/Q3 knockout times rather than a single aggregate qualifying time.
   - `q1` / `q1Millis` (55 null, **1.06%**): Drivers who did not set a Q1 lap time.
   - `q2` / `q2Millis` (1,376 null, **26.51%**), `q3` / `q3Millis` (2,697 null, **51.97%**): Expected knockout elimination nulls.
   - `gap` / `gapMillis` (2,956 null, **56.96%**), `interval` / `intervalMillis` (2,957 null, **56.97%**): Only recorded for Q3/final qualifying positions relative to pole/car ahead.
   - `positionNumber` (77 null, **1.48%**), `laps` (13 null, **0.25%**): Unclassified/disqualified/no-time qualifying entries.

4. **`driver_standings` (5,364 rows, 10 columns) & `constructor_standings` (2,599 rows, 11 columns):**
   - `positionsGained`: Null in **194** rows (3.62%) of `driver_standings` and **117** rows (4.50%) of `constructor_standings`—primarily Round 1 of each season or a driver/constructor's first appearance where no prior round position exists.

5. **Reference Collections (`drivers`, `constructors`, `circuits`):**
   - `drivers` (59 rows): `dateOfDeath` 100% null (all 59 drivers are living); `secondNationalityCountryId` 96.61% null (57/59); `permanentNumber` 52.54% null (31/59—reserve/substitute drivers or drivers prior to permanent numbering); `bestSprintRaceResult` 38.98% null (23/59—drivers who retired before Sprint races began in 2021).
   - `constructors` (23 rows): `bestSprintRaceResult` 34.78% null (8/23—constructors that exited before 2021).
   - `circuits` (33 rows): `previousNames` 72.73% null (24/33—circuits without recorded historical name changes).

---

## 2. Duplicate Records & Unique Identifier Validation

Every collection had **0 exact duplicate rows**. All proposed candidate keys were tested on the 2015–2026 filtered datasets:

| Collection | Candidate Key Tested | Null Key Rows | Duplicate Combinations | Unique? | Final Recommendation |
|---|---|---:|---:|---|---|
| `drivers` | `id` | 0 | 0 | **Yes** | Use `id` as primary identifier |
| `constructors` | `id` | 0 | 0 | **Yes** | Use `id` as primary identifier |
| `circuits` | `id` | 0 | 0 | **Yes** | Use `id` as primary identifier |
| `races` | `id` (and `year` + `round`) | 0 | 0 | **Yes** | Use `id` as primary identifier |
| `race_results` | `raceId` + `driverId` | 0 | 0 | **Yes** | Use `(raceId, driverId)` (note: `sharedCar` is `false` for all 5,207 rows in 2015–2026) |
| `qualifying_results` | `raceId` + `driverId` | 0 | 0 | **Yes** | Use `(raceId, driverId)` |
| `pit_stops` | `raceId` + `driverId` + `stop` | 0 | 0 | **Yes** | Use `(raceId, driverId, stop)` |
| `driver_standings` | `raceId` + `driverId` | 0 | 0 | **Yes** | Use `(raceId, driverId)` |
| `constructor_standings` | `raceId` + `constructorId` | 0 | 0 | **Yes** | Use `(raceId, constructorId)` (include `engineManufacturerId` if ever expanding pre-2015) |

*Note on Historical Patterns:* Although `sharedCar` (`true`) and multiple `engineManufacturerId` entries per constructor per race occurred in earlier F1 eras (e.g., 1950s–1980s), **0** such cases occur in 2015–2026.

---

## 3. Foreign-Key Relationship Validation

All **22** foreign-key relationships (14 core + 8 engine/tyre/GP references) were checked against the filtered reference sets and raw lookup tables:

- **Total relationships checked:** 22
- **Valid references:** **100%** across every single check
- **Orphan references:** **0**
- **Null foreign keys:** **0**

Every `raceId`, `driverId`, `constructorId`, `circuitId`, `engineManufacturerId`, `tyreManufacturerId`, and `grandPrixId` resolves cleanly.

---

## 4. Validity, Unusual Values & Pit-Stop Investigation (Task E)

### A. Pit-Stop Data Investigation (`pit_stops`, n = 9,117)

1. **What `time` and `timeMillis` Actually Measure:**
   - In F1DB (sourced from FIA/Ergast pit-stop timing), `time` (`MM:SS.mmm` or `SS.mmm`) and `timeMillis` (integer milliseconds) measure **total pit-lane elapsed time** (from pit-lane entry loop to pit-lane exit loop), **NOT** the stationary 2–3 second tyre-change duration.
   - Consequently, even normal pit stops average ~20–26 seconds depending on circuit pit-lane length and speed limit (60–80 km/h).

2. **Observed Distribution (2015–2026):**
   - **Missing `timeMillis`:** `0` rows (0.00%).
   - **Minimum:** `12,804 ms` (12.804 s) — 2025 Australian GP (`raceId=1126`, Lando Norris, Lap 4, Stop 3).
   - **5th Percentile:** `18,578 ms` (18.58 s)
   - **Median:** `23,946 ms` (23.95 s)
   - **Mean:** `101,960.38 ms` (101.96 s — heavily right-skewed!)
   - **95th Percentile:** `732,022 ms` (12.20 min)
   - **99th Percentile:** `2,008,789 ms` (33.48 min)
   - **Maximum (2015–2026):** `3,069,017 ms` (51 min 09.017 s — `51:09.017`) at the **2022 British Grand Prix** (`raceId=1067`, Round 10, Lap 1, Stop 1, Lance Stroll; 15+ drivers recorded ~50:31–51:09 on Lap 1).
   - *(Note: The ~3.7 million ms maximum observed in the earlier full-history audit was `3,707,606 ms` in the pre-2015 raw dataset.)*

3. **Why Extreme High Values Occur:**
   - **477** pit stops exceed 300,000 ms (5 minutes), and **514** exceed 60,000 ms (1 minute).
   - These represent **red-flag race suspensions** where cars enter the pit lane and wait stationary until the race resumes (the pit-lane clock keeps running), or major in-garage repairs.
   - Notice that **2025** had **0** stops > 60s (max `56,757 ms`), whereas **2021** had **110** and **2023** had **104** due to multiple red-flag races.

4. **Recommended Handling for Phase 2 Analysis:**
   - **Do NOT delete** red-flag pit stops from the stored MongoDB collection.
   - In Phase 2 analytical queries, **separate normal racing pit stops from red-flag/anomaly stops** using a documented threshold (e.g., `timeMillis <= 60000` or circuit-specific IQR filtering) AND report **median** rather than mean pit-lane time, while explicitly noting that pit-lane length varies by circuit.

### B. Other Unusual / Notable Values in `race_results`
- **Half-point race:** `raceId=1047` (2021 Belgian GP, Round 12) awarded half points (`0.5`, `7.5`, `12.5`, etc.) due to rain stoppage after 1 lap.
- **Maximum 26 points:** Occurred in 2019–2024 when a race winner also earned the +1 fastest-lap bonus point (removed in 2025).
- **Negative `positionsGained`:** 1,267 rows (min `-18`), which is valid and represents positions lost from starting grid to finish.
- **`pitStops = 0` (343 rows):** Valid for 0-stop races (e.g., Lap 1 retirements or red-flag tyre changes without a racing pit stop).

---

## 5. Historical Limitations (2015–2026)

1. **Points System Changes:** Fastest-lap bonus point (+1 for top-10 finisher) applied from **2019–2024** only; abolished in **2025**. Sprint races (2021–2026) also award points (top 3 in 2021; top 8 from 2022+) that are included in `driver_standings`/`constructor_standings` but not in Grand Prix `race_results.points`.
2. **Season Length Expansion:** Races per season ranged from **17** (2020) to **24** (2024–2025), making raw total season points non-comparable without normalising per race.
3. **Regulation Eras:** Major aerodynamic/technical resets in **2017**, **2022** (ground effect), and **2026** (new power-unit & chassis regulations) affect constructor competitiveness and lap/pit-stop baselines.
4. **Constructor Renamings & Driver Substitutions:** Teams rebranded (e.g., Force India → Racing Point → Aston Martin; Sauber → Alfa Romeo → Kick Sauber; Toro Rosso → AlphaTauri → RB / Racing Bulls) and drivers substituted mid-season, which must be accounted for in longitudinal comparisons.
