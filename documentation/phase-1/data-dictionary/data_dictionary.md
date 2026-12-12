# Deliverable 4: Complete Data Dictionary (2015–2026)
**Source:** F1DB `v2026.23.0` (filtered 2015–2026 working CSVs)  
**Evidence:** Observed types, examples, and null percentages are verified directly from `project/documentation/phase-1/evidence/audit_metrics.json`.

---

## 1. Key Field Distinctions (PGDM Study Guide)

| Field(s) | Plain-English Meaning & Important Distinction |
|---|---|
| `time` vs `timeMillis` | `time` is a human-readable string (e.g., `1:27:38.493` or `23.946`); `timeMillis` is the exact numeric value in milliseconds. Always use `timeMillis` for MongoDB math/sorting. In `pit_stops`, it is **total pit-lane elapsed time**, not stationary tyre-change time. |
| `gap`/`gapMillis` vs `interval`/`intervalMillis` | `gap` is time behind the **1st-place leader/pole-sitter**; `interval` is time behind the **car immediately ahead**. |
| `positionNumber` vs `positionText` | `positionNumber` is an integer rank (`1..20`, null if `DNF`/`DNS`/`DSQ`/`NC`); `positionText` is always populated and shows status codes (`DNF`, `DNS`, `DSQ`, `NC`). |
| `qualificationPositionNumber` vs `gridPositionNumber` | `qualificationPositionNumber` is where the driver **qualified on track**; `gridPositionNumber` is where they **actually started** after grid penalties or pit-lane starts. |
| `positionsGained` | `gridPositionNumber - positionNumber` (in `race_results`) or round-to-round rank change (in standings). Positive = gained places; negative = lost places. |
| `points` | Championship points scored. In `race_results`, `0` points is stored as `null` (use `$ifNull` in MongoDB). Standings `points` are cumulative season totals including Sprint points. |
| `pitStops` | Count of pit stops in `race_results` (stored as `0` for Lap 1 retirements, `null` for 20 DNS/non-start entries). |
| `sharedCar` | Historical pre-1960s flag indicating two drivers shared one chassis; **always `false`** in 2015–2026. |
| `championshipWon` | Boolean in `driver_standings` / `constructor_standings` marking the exact race round where the title was mathematically clinched. |

---

## 2. Field-Level Dictionary for All Nine Core Collections

### Collection: `races` (256 rows, 47 fields)

| # | Field Name | Meaning | Observed Type | Example | Nulls Occur? | Key Role | Unit | Limitation / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `id` | Unique slug or integer identifier for the record. | `integer` | `917` | No (0%) | Primary Key | — | Immutable identifier used for joins. |
| 2 | `year` | Championship season year. | `integer` | `2015` | No (0%) | Attribute | Year | Filtered to 2015–2026. |
| 3 | `round` | Sequential round number within the season. | `integer` | `1` | No (0%) | Attribute | Integer | Season round counts vary (17–24). |
| 4 | `date` | Race day date (YYYY-MM-DD). | `string` | `2015-03-15` | No (0%) | Attribute | Date | — |
| 5 | `time` | Scheduled race start time (UTC). | `string` | `15:00` | Yes (185 / 72.27%) | Attribute | Time (HH:MM) | 72.27% null in 2015–2026. |
| 6 | `grandPrixId` | Grand Prix event slug. | `string` | `australia` | No (0%) | Foreign Key (grands-prix) | — | — |
| 7 | `officialName` | Official FIA event title. | `string` | `2015 Formula 1 Rolex Australian Grand Prix` | No (0%) | Attribute | — | Includes title sponsors. |
| 8 | `qualifyingFormat` | Qualifying format code (e.g., KNOCKOUT). | `string` | `KNOCKOUT` | No (0%) | Attribute | — | — |
| 9 | `sprintQualifyingFormat` | Sprint qualifying format code, if Sprint weekend. | `string` | `SPRINT_SHOOTOUT` | Yes (232 / 90.62%) | Attribute | — | 90.62% null. |
| 10 | `circuitId` | Circuit slug. | `string` | `melbourne` | No (0%) | Foreign Key (circuits.id) | — | Joins to circuits. |
| 11 | `circuitLayoutId` | Specific circuit layout identifier. | `string` | `melbourne-1` | No (0%) | Foreign Key (circuits-layouts) | — | — |
| 12 | `circuitType` | Circuit type at the time of the race. | `string` | `STREET` | No (0%) | Attribute | — | — |
| 13 | `direction` | Track direction. | `string` | `CLOCKWISE` | No (0%) | Attribute | — | — |
| 14 | `courseLength` | Exact lap length used in this race. | `float` | `5.303` | No (0%) | Attribute | Kilometres | — |
| 15 | `turns` | Number of turns used in this race. | `integer` | `16` | No (0%) | Attribute | Count | — |
| 16 | `laps` | Actual race laps completed by winner. | `integer` | `58` | No (0%) | Attribute | Laps | May be less than scheduledLaps due to red flags/time limit. |
| 17 | `distance` | Actual race distance completed. | `float` | `307.574` | No (0%) | Attribute | Kilometres | — |
| 18 | `scheduledLaps` | Originally scheduled race laps. | `integer` | `70` | Yes (235 / 91.8%) | Attribute | Laps | 91.80% null. |
| 19 | `scheduledDistance` | Originally scheduled race distance. | `float` | `306.630` | Yes (235 / 91.8%) | Attribute | Kilometres | 91.80% null. |
| 20 | `driversChampionshipDecider` | True if Drivers' Championship was mathematically decided at this race. | `boolean` | `false` | No (0%) | Attribute | Boolean | — |
| 21 | `constructorsChampionshipDecider` | True if Constructors' Championship was decided at this race. | `boolean` | `false` | No (0%) | Attribute | Boolean | — |
| 22 | `preQualifyingDate` | Session schedule/sprint metadata (preQualifyingDate). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 23 | `preQualifyingTime` | Session schedule/sprint metadata (preQualifyingTime). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 24 | `freePractice1Date` | Session schedule/sprint metadata (freePractice1Date). | `string` | `2024-02-29` | Yes (185 / 72.27%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 25 | `freePractice1Time` | Session schedule/sprint metadata (freePractice1Time). | `string` | `11:30` | Yes (185 / 72.27%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 26 | `freePractice2Date` | Session schedule/sprint metadata (freePractice2Date). | `string` | `2024-02-29` | Yes (203 / 79.3%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 27 | `freePractice2Time` | Session schedule/sprint metadata (freePractice2Time). | `string` | `15:00` | Yes (203 / 79.3%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 28 | `freePractice3Date` | Session schedule/sprint metadata (freePractice3Date). | `string` | `2024-03-01` | Yes (203 / 79.3%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 29 | `freePractice3Time` | Session schedule/sprint metadata (freePractice3Time). | `string` | `12:30` | Yes (203 / 79.3%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 30 | `freePractice4Date` | Session schedule/sprint metadata (freePractice4Date). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 31 | `freePractice4Time` | Session schedule/sprint metadata (freePractice4Time). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 32 | `qualifying1Date` | Session schedule/sprint metadata (qualifying1Date). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 33 | `qualifying1Time` | Session schedule/sprint metadata (qualifying1Time). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 34 | `qualifying2Date` | Session schedule/sprint metadata (qualifying2Date). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 35 | `qualifying2Time` | Session schedule/sprint metadata (qualifying2Time). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 36 | `qualifyingDate` | Session schedule/sprint metadata (qualifyingDate). | `string` | `2024-03-01` | Yes (185 / 72.27%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 37 | `qualifyingTime` | Session schedule/sprint metadata (qualifyingTime). | `string` | `16:00` | Yes (185 / 72.27%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 38 | `sprintQualifyingDate` | Session schedule/sprint metadata (sprintQualifyingDate). | `string` | `2024-04-19` | Yes (238 / 92.97%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 39 | `sprintQualifyingTime` | Session schedule/sprint metadata (sprintQualifyingTime). | `string` | `07:30` | Yes (238 / 92.97%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 40 | `sprintRaceDate` | Session schedule/sprint metadata (sprintRaceDate). | `string` | `2024-04-20` | Yes (238 / 92.97%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 41 | `sprintRaceTime` | Session schedule/sprint metadata (sprintRaceTime). | `string` | `03:00` | Yes (238 / 92.97%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 42 | `sprintRaceLaps` | Session schedule/sprint metadata (sprintRaceLaps). | `integer` | `17` | Yes (226 / 88.28%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 43 | `sprintRaceDistance` | Session schedule/sprint metadata (sprintRaceDistance). | `float` | `100.013` | Yes (226 / 88.28%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 44 | `sprintRaceScheduledLaps` | Session schedule/sprint metadata (sprintRaceScheduledLaps). | `integer` | `24` | Yes (252 / 98.44%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 45 | `sprintRaceScheduledDistance` | Session schedule/sprint metadata (sprintRaceScheduledDistance). | `float` | `103.506` | Yes (252 / 98.44%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 46 | `warmingUpDate` | Session schedule/sprint metadata (warmingUpDate). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |
| 47 | `warmingUpTime` | Session schedule/sprint metadata (warmingUpTime). | `all-null` | *(all null)* | Yes (256 / 100.0%) | Attribute | Date/Time/Numeric | Often null (legacy formats or non-Sprint weekends). |

### Collection: `race_results` (5,207 rows, 34 fields)

| # | Field Name | Meaning | Observed Type | Example | Nulls Occur? | Key Role | Unit | Limitation / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `raceId` | Identifier of the Grand Prix race. | `integer` | `917` | No (0%) | Composite PK + FK | — | Links race-level records to races. |
| 2 | `year` | Championship season year. | `integer` | `2015` | No (0%) | Attribute | Year | Filtered to 2015–2026. |
| 3 | `round` | Sequential round number within the season. | `integer` | `1` | No (0%) | Attribute | Integer | Season round counts vary (17–24). |
| 4 | `positionDisplayOrder` | Sequential display ordering used by F1DB. | `integer` | `1` | No (0%) | Attribute | Integer | Guaranteed unique within a race; includes non-finishers. |
| 5 | `positionNumber` | Official numeric classification rank. | `integer` | `1` | Yes (778 / 14.94%) | Attribute | Rank | Null for non-classified/DNF/DNS/DSQ/NC entries. |
| 6 | `positionText` | Official position or status code (e.g., 1, DNF, DNS, DSQ, NC). | `string` | `1` | No (0%) | Attribute | — | Text representation; use for status filtering. |
| 7 | `driverNumber` | Car number assigned to the driver for that event. | `integer` | `44` | No (0%) | Attribute | Integer | Can change for substitute drivers. |
| 8 | `driverId` | Unique slug identifier of the driver. | `string` | `lewis-hamilton` | No (0%) | Composite PK + FK | — | Joins to drivers collection. |
| 9 | `constructorId` | Unique slug identifier of the constructor/team. | `string` | `mercedes` | No (0%) | Foreign Key (constructors.id) | — | Team names evolve across seasons (e.g., Force India -> Aston Martin). |
| 10 | `engineManufacturerId` | Slug identifier of the power-unit manufacturer. | `string` | `mercedes` | No (0%) | Foreign Key (engine-manufacturers) | — | Lookup table outside 9 core collections; slug is readable. |
| 11 | `tyreManufacturerId` | Slug identifier of the tyre supplier. | `string` | `pirelli` | No (0%) | Foreign Key (tyre-manufacturers) | — | Always 'pirelli' in 2015–2026. |
| 12 | `sharedCar` | True if multiple drivers shared the same car in this race. | `boolean` | `false` | No (0%) | Attribute | Boolean | Always false in 2015–2026 (historical pre-1960s rule). |
| 13 | `laps` | Number of laps completed. | `integer` | `58` | Yes (43 / 0.83%) | Attribute | Laps | Null if driver did not start or no lap count recorded. |
| 14 | `time` | Winner's total race time or finisher's race time. | `string` | `1:31:54.067` | Yes (2,404 / 46.17%) | Attribute | Formatted string | 46.17% null (lapped/retired cars). |
| 15 | `timeMillis` | Winner's/finisher's total race time in ms. | `integer` | `5514067` | Yes (2,404 / 46.17%) | Attribute | Milliseconds | 46.17% null. |
| 16 | `timePenalty` | Applied time penalty in seconds. | `float` | `5.000` | Yes (4,963 / 95.31%) | Attribute | Seconds | 95.31% null (only when penalised). |
| 17 | `timePenaltyMillis` | Applied time penalty in milliseconds. | `integer` | `5000` | Yes (4,963 / 95.31%) | Attribute | Milliseconds | 95.31% null. |
| 18 | `gap` | Formatted time gap behind the leader / pole-sitter. | `string` | `+1.360` | Yes (1,124 / 21.59%) | Attribute | Formatted string | Null for leader/pole or lapped/retired cars. |
| 19 | `gapMillis` | Numeric time gap behind leader / pole-sitter in milliseconds. | `integer` | `1360` | Yes (2,660 / 51.09%) | Attribute | Milliseconds | Null for leader/pole or lapped/retired cars. |
| 20 | `gapLaps` | Number of laps behind the race winner. | `integer` | `1` | Yes (3,671 / 70.5%) | Attribute | Laps | 70.50% null (populated for lapped finishers). |
| 21 | `interval` | Formatted time gap behind the car immediately ahead. | `string` | `+1.360` | Yes (2,665 / 51.18%) | Attribute | Formatted string | Null for leader/pole or lapped/retired cars. |
| 22 | `intervalMillis` | Numeric time gap behind the car immediately ahead in milliseconds. | `integer` | `1360` | Yes (2,665 / 51.18%) | Attribute | Milliseconds | Null for leader/pole or lapped/retired cars. |
| 23 | `reasonRetired` | Official retirement/DNF reason. | `string` | `Wheel` | Yes (4,330 / 83.16%) | Attribute | — | 83.16% null (only for non-finishers). |
| 24 | `points` | Championship points awarded. | `float` | `25` | Yes (2,647 / 50.84%) | Attribute | Points | Null when 0 points scored in race_results; includes Sprint points in standings. |
| 25 | `polePosition` | True if driver started from pole position. | `boolean` | `true` | No (0%) | Attribute | Boolean | — |
| 26 | `qualificationPositionNumber` | Numeric qualifying classification rank. | `integer` | `1` | Yes (96 / 1.84%) | Attribute | Rank | Before grid penalties are applied. |
| 27 | `qualificationPositionText` | Text qualifying rank or status. | `string` | `1` | Yes (17 / 0.33%) | Attribute | — | — |
| 28 | `gridPositionNumber` | Actual starting grid slot. | `integer` | `1` | Yes (147 / 2.82%) | Attribute | Rank | Reflects grid penalties; null for pit-lane starts/DNS. |
| 29 | `gridPositionText` | Text starting grid slot or PL (pit lane). | `string` | `1` | Yes (15 / 0.29%) | Attribute | — | — |
| 30 | `positionsGained` | Net positions gained (+) or lost (-) relative to starting grid or prior round. | `integer` | `0` | Yes (778 / 14.94%) | Attribute | Positions | Negative values are valid (positions lost). |
| 31 | `pitStops` | Total pit stops recorded for the driver in this race. | `integer` | `1` | Yes (20 / 0.38%) | Attribute | Count | 0 is valid (e.g., Lap 1 DNF); 20 rows null (0.38%). |
| 32 | `fastestLap` | True if driver set the race's overall fastest lap. | `boolean` | `true` | Yes (20 / 0.38%) | Attribute | Boolean | 20 rows null (0.38%). |
| 33 | `driverOfTheDay` | True if driver won fan Driver of the Day. | `boolean` | `false` | Yes (400 / 7.68%) | Attribute | Boolean | 7.68% null (award began in 2016). |
| 34 | `grandSlam` | True if driver achieved pole, win, fastest lap, and led every lap. | `boolean` | `false` | No (0%) | Attribute | Boolean | Rare event. |

### Collection: `qualifying_results` (5,190 rows, 24 fields)

| # | Field Name | Meaning | Observed Type | Example | Nulls Occur? | Key Role | Unit | Limitation / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `raceId` | Identifier of the Grand Prix race. | `integer` | `917` | No (0%) | Composite PK + FK | — | Links race-level records to races. |
| 2 | `year` | Championship season year. | `integer` | `2015` | No (0%) | Attribute | Year | Filtered to 2015–2026. |
| 3 | `round` | Sequential round number within the season. | `integer` | `1` | No (0%) | Attribute | Integer | Season round counts vary (17–24). |
| 4 | `positionDisplayOrder` | Sequential display ordering used by F1DB. | `integer` | `1` | No (0%) | Attribute | Integer | Guaranteed unique within a race; includes non-finishers. |
| 5 | `positionNumber` | Official numeric classification rank. | `integer` | `1` | Yes (77 / 1.48%) | Attribute | Rank | Null for non-classified/DNF/DNS/DSQ/NC entries. |
| 6 | `positionText` | Official position or status code (e.g., 1, DNF, DNS, DSQ, NC). | `string` | `1` | No (0%) | Attribute | — | Text representation; use for status filtering. |
| 7 | `driverNumber` | Car number assigned to the driver for that event. | `integer` | `44` | No (0%) | Attribute | Integer | Can change for substitute drivers. |
| 8 | `driverId` | Unique slug identifier of the driver. | `string` | `lewis-hamilton` | No (0%) | Composite PK + FK | — | Joins to drivers collection. |
| 9 | `constructorId` | Unique slug identifier of the constructor/team. | `string` | `mercedes` | No (0%) | Foreign Key (constructors.id) | — | Team names evolve across seasons (e.g., Force India -> Aston Martin). |
| 10 | `engineManufacturerId` | Slug identifier of the power-unit manufacturer. | `string` | `mercedes` | No (0%) | Foreign Key (engine-manufacturers) | — | Lookup table outside 9 core collections; slug is readable. |
| 11 | `tyreManufacturerId` | Slug identifier of the tyre supplier. | `string` | `pirelli` | No (0%) | Foreign Key (tyre-manufacturers) | — | Always 'pirelli' in 2015–2026. |
| 12 | `time` | Single-session aggregate qualifying time (legacy). | `all-null` | *(all null)* | Yes (5,190 / 100.0%) | Attribute | Formatted string | 100% null in 2015–2026 (knockout Q1/Q2/Q3 used instead). |
| 13 | `timeMillis` | Legacy qualifying time in ms. | `all-null` | *(all null)* | Yes (5,190 / 100.0%) | Attribute | Milliseconds | 100% null in 2015–2026. |
| 14 | `q1` | Best Q1 lap time. | `string` | `1:28.586` | Yes (55 / 1.06%) | Attribute | Formatted string | 1.06% null (no time set). |
| 15 | `q1Millis` | Best Q1 lap time in ms. | `integer` | `88586` | Yes (55 / 1.06%) | Attribute | Milliseconds | 1.06% null. |
| 16 | `q2` | Best Q2 lap time. | `string` | `1:26.894` | Yes (1,376 / 26.51%) | Attribute | Formatted string | 26.51% null (eliminated in Q1). |
| 17 | `q2Millis` | Best Q2 lap time in ms. | `integer` | `86894` | Yes (1,376 / 26.51%) | Attribute | Milliseconds | 26.51% null. |
| 18 | `q3` | Best Q3 lap time. | `string` | `1:26.327` | Yes (2,697 / 51.97%) | Attribute | Formatted string | 51.97% null (eliminated in Q1/Q2). |
| 19 | `q3Millis` | Best Q3 lap time in ms. | `integer` | `86327` | Yes (2,697 / 51.97%) | Attribute | Milliseconds | 51.97% null. |
| 20 | `gap` | Formatted time gap behind the leader / pole-sitter. | `float` | `+0.594` | Yes (2,956 / 56.96%) | Attribute | Formatted string | Null for leader/pole or lapped/retired cars. |
| 21 | `gapMillis` | Numeric time gap behind leader / pole-sitter in milliseconds. | `integer` | `594` | Yes (2,956 / 56.96%) | Attribute | Milliseconds | Null for leader/pole or lapped/retired cars. |
| 22 | `interval` | Formatted time gap behind the car immediately ahead. | `float` | `+0.594` | Yes (2,957 / 56.97%) | Attribute | Formatted string | Null for leader/pole or lapped/retired cars. |
| 23 | `intervalMillis` | Numeric time gap behind the car immediately ahead in milliseconds. | `integer` | `594` | Yes (2,957 / 56.97%) | Attribute | Milliseconds | Null for leader/pole or lapped/retired cars. |
| 24 | `laps` | Number of laps completed. | `integer` | `16` | Yes (13 / 0.25%) | Attribute | Laps | Null if driver did not start or no lap count recorded. |

### Collection: `pit_stops` (9,117 rows, 15 fields)

| # | Field Name | Meaning | Observed Type | Example | Nulls Occur? | Key Role | Unit | Limitation / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `raceId` | Identifier of the Grand Prix race. | `integer` | `917` | No (0%) | Composite PK + FK | — | Links race-level records to races. |
| 2 | `year` | Championship season year. | `integer` | `2015` | No (0%) | Attribute | Year | Filtered to 2015–2026. |
| 3 | `round` | Sequential round number within the season. | `integer` | `1` | No (0%) | Attribute | Integer | Season round counts vary (17–24). |
| 4 | `positionDisplayOrder` | Sequential display ordering used by F1DB. | `integer` | `1` | No (0%) | Attribute | Integer | Guaranteed unique within a race; includes non-finishers. |
| 5 | `positionNumber` | Official numeric classification rank. | `integer` | `1` | No (0%) | Attribute | Rank | Null for non-classified/DNF/DNS/DSQ/NC entries. |
| 6 | `positionText` | Official position or status code (e.g., 1, DNF, DNS, DSQ, NC). | `integer` | `1` | No (0%) | Attribute | — | Text representation; use for status filtering. |
| 7 | `driverNumber` | Car number assigned to the driver for that event. | `integer` | `9` | No (0%) | Attribute | Integer | Can change for substitute drivers. |
| 8 | `driverId` | Unique slug identifier of the driver. | `string` | `marcus-ericsson` | No (0%) | Composite PK + FK | — | Joins to drivers collection. |
| 9 | `constructorId` | Unique slug identifier of the constructor/team. | `string` | `sauber` | No (0%) | Foreign Key (constructors.id) | — | Team names evolve across seasons (e.g., Force India -> Aston Martin). |
| 10 | `engineManufacturerId` | Slug identifier of the power-unit manufacturer. | `string` | `ferrari` | No (0%) | Foreign Key (engine-manufacturers) | — | Lookup table outside 9 core collections; slug is readable. |
| 11 | `tyreManufacturerId` | Slug identifier of the tyre supplier. | `string` | `pirelli` | No (0%) | Foreign Key (tyre-manufacturers) | — | Always 'pirelli' in 2015–2026. |
| 12 | `stop` | Sequential pit-stop number for that driver in that race (1, 2, 3...). | `integer` | `1` | No (0%) | Composite PK | Integer | Part of unique key (raceId, driverId, stop). |
| 13 | `lap` | Race lap on which the pit stop occurred. | `integer` | `1` | No (0%) | Attribute | Lap | — |
| 14 | `time` | Total pit-lane elapsed time (entry to exit). | `string` | `22.681` | No (0%) | Attribute | Formatted string | Includes pit-lane driving & red-flag stops; NOT stationary tyre-change time. |
| 15 | `timeMillis` | Total pit-lane elapsed time in milliseconds. | `integer` | `22681` | No (0%) | Attribute | Milliseconds | Right-skewed due to red flags (max 3,069,017 ms in 2015–2026). |

### Collection: `driver_standings` (5,364 rows, 10 fields)

| # | Field Name | Meaning | Observed Type | Example | Nulls Occur? | Key Role | Unit | Limitation / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `raceId` | Identifier of the Grand Prix race. | `integer` | `917` | No (0%) | Composite PK + FK | — | Links race-level records to races. |
| 2 | `year` | Championship season year. | `integer` | `2015` | No (0%) | Attribute | Year | Filtered to 2015–2026. |
| 3 | `round` | Sequential round number within the season. | `integer` | `1` | No (0%) | Attribute | Integer | Season round counts vary (17–24). |
| 4 | `positionDisplayOrder` | Sequential display ordering used by F1DB. | `integer` | `1` | No (0%) | Attribute | Integer | Guaranteed unique within a race; includes non-finishers. |
| 5 | `positionNumber` | Official numeric classification rank. | `integer` | `1` | No (0%) | Attribute | Rank | Null for non-classified/DNF/DNS/DSQ/NC entries. |
| 6 | `positionText` | Official position or status code (e.g., 1, DNF, DNS, DSQ, NC). | `integer` | `1` | No (0%) | Attribute | — | Text representation; use for status filtering. |
| 7 | `driverId` | Unique slug identifier of the driver. | `string` | `lewis-hamilton` | No (0%) | Composite PK + FK | — | Joins to drivers collection. |
| 8 | `points` | Championship points awarded. | `float` | `25` | No (0%) | Attribute | Points | Null when 0 points scored in race_results; includes Sprint points in standings. |
| 9 | `positionsGained` | Net positions gained (+) or lost (-) relative to starting grid or prior round. | `integer` | `0` | Yes (194 / 3.62%) | Attribute | Positions | Negative values are valid (positions lost). |
| 10 | `championshipWon` | Indicates whether driver/constructor clinched the title at this round. | `boolean` | `false` | No (0%) | Attribute | Boolean | True only at the championship-deciding round. |

### Collection: `constructor_standings` (2,599 rows, 11 fields)

| # | Field Name | Meaning | Observed Type | Example | Nulls Occur? | Key Role | Unit | Limitation / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `raceId` | Identifier of the Grand Prix race. | `integer` | `917` | No (0%) | Composite PK + FK | — | Links race-level records to races. |
| 2 | `year` | Championship season year. | `integer` | `2015` | No (0%) | Attribute | Year | Filtered to 2015–2026. |
| 3 | `round` | Sequential round number within the season. | `integer` | `1` | No (0%) | Attribute | Integer | Season round counts vary (17–24). |
| 4 | `positionDisplayOrder` | Sequential display ordering used by F1DB. | `integer` | `1` | No (0%) | Attribute | Integer | Guaranteed unique within a race; includes non-finishers. |
| 5 | `positionNumber` | Official numeric classification rank. | `integer` | `1` | No (0%) | Attribute | Rank | Null for non-classified/DNF/DNS/DSQ/NC entries. |
| 6 | `positionText` | Official position or status code (e.g., 1, DNF, DNS, DSQ, NC). | `integer` | `1` | No (0%) | Attribute | — | Text representation; use for status filtering. |
| 7 | `constructorId` | Unique slug identifier of the constructor/team. | `string` | `mercedes` | No (0%) | Composite PK + FK | — | Team names evolve across seasons (e.g., Force India -> Aston Martin). |
| 8 | `engineManufacturerId` | Slug identifier of the power-unit manufacturer. | `string` | `mercedes` | No (0%) | Foreign Key (engine-manufacturers) | — | Lookup table outside 9 core collections; slug is readable. |
| 9 | `points` | Championship points awarded. | `float` | `43` | No (0%) | Attribute | Points | Null when 0 points scored in race_results; includes Sprint points in standings. |
| 10 | `positionsGained` | Net positions gained (+) or lost (-) relative to starting grid or prior round. | `integer` | `0` | Yes (117 / 4.5%) | Attribute | Positions | Negative values are valid (positions lost). |
| 11 | `championshipWon` | Indicates whether driver/constructor clinched the title at this round. | `boolean` | `false` | No (0%) | Attribute | Boolean | True only at the championship-deciding round. |

### Collection: `drivers` (59 rows, 32 fields)

| # | Field Name | Meaning | Observed Type | Example | Nulls Occur? | Key Role | Unit | Limitation / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `id` | Unique slug or integer identifier for the record. | `string` | `alexander-albon` | No (0%) | Primary Key | — | Immutable identifier used for joins. |
| 2 | `name` | Common display name. | `string` | `Alexander Albon` | No (0%) | Attribute | — | May reflect current/latest branding. |
| 3 | `firstName` | Driver's given name. | `string` | `Alexander` | No (0%) | Attribute | — | — |
| 4 | `lastName` | Driver's family name. | `string` | `Albon` | No (0%) | Attribute | — | — |
| 5 | `fullName` | Official full name. | `string` | `Alexander Philippe Albon Ansusinha` | No (0%) | Attribute | — | May be longer than display name. |
| 6 | `abbreviation` | 3-letter FIA timing-screen code (e.g., VER, HAM). | `string` | `ALB` | No (0%) | Attribute | — | Not guaranteed globally unique across eras. |
| 7 | `permanentNumber` | Driver's chosen permanent race number. | `integer` | `23` | Yes (31 / 52.54%) | Attribute | Integer | Null for reserve/test drivers or pre-2014 rules. |
| 8 | `gender` | Driver gender. | `string` | `MALE` | No (0%) | Attribute | — | — |
| 9 | `dateOfBirth` | Date of birth (YYYY-MM-DD). | `string` | `1996-03-23` | No (0%) | Attribute | Date | — |
| 10 | `dateOfDeath` | Date of death (YYYY-MM-DD). | `all-null` | *(all null)* | Yes (59 / 100.0%) | Attribute | Date | 100% null for 2015–2026 drivers (all living). |
| 11 | `placeOfBirth` | City/town of birth. | `string` | `London` | No (0%) | Attribute | — | — |
| 12 | `countryOfBirthCountryId` | Country of birth slug. | `string` | `united-kingdom` | No (0%) | Foreign Key (countries) | — | — |
| 13 | `nationalityCountryId` | Primary racing nationality slug. | `string` | `thailand` | No (0%) | Foreign Key (countries) | — | — |
| 14 | `secondNationalityCountryId` | Secondary nationality slug, if applicable. | `string` | `mauritania` | Yes (57 / 96.61%) | Foreign Key (countries) | — | 96.61% null. |
| 15 | `bestChampionshipPosition` | All-time career best championship finish. | `integer` | `7` | No (0%) | Attribute | Rank | Career-wide stat (not restricted to 2015–2026). |
| 16 | `bestStartingGridPosition` | All-time career best starting grid position. | `integer` | `4` | No (0%) | Attribute | Rank | Career-wide stat. |
| 17 | `bestRaceResult` | All-time career best Grand Prix finish. | `integer` | `3` | No (0%) | Attribute | Rank | Career-wide stat. |
| 18 | `bestSprintRaceResult` | All-time career best Sprint finish. | `integer` | `6` | Yes (23 / 38.98%) | Attribute | Rank | Null for drivers retired before 2021. |
| 19 | `totalChampionshipWins` | All-time career World Championships won. | `integer` | `0` | No (0%) | Attribute | Count | Career-wide; do NOT use as 2015–2026 total. |
| 20 | `totalRaceEntries` | All-time career Grand Prix entries. | `integer` | `152` | No (0%) | Attribute | Count | Career-wide. |
| 21 | `totalRaceStarts` | All-time career Grand Prix starts. | `integer` | `149` | No (0%) | Attribute | Count | Career-wide. |
| 22 | `totalRaceWins` | All-time career Grand Prix wins. | `integer` | `0` | No (0%) | Attribute | Count | Career-wide. |
| 23 | `totalRaceLaps` | All-time career laps raced. | `integer` | `8077` | No (0%) | Attribute | Laps | Career-wide. |
| 24 | `totalPodiums` | All-time career podium finishes. | `integer` | `2` | No (0%) | Attribute | Count | Career-wide. |
| 25 | `totalPoints` | All-time career points (historical systems). | `float` | `318` | No (0%) | Attribute | Points | Career-wide. |
| 26 | `totalChampionshipPoints` | All-time career championship points. | `float` | `318` | No (0%) | Attribute | Points | Career-wide. |
| 27 | `totalPolePositions` | All-time career pole positions. | `integer` | `0` | No (0%) | Attribute | Count | Career-wide. |
| 28 | `totalFastestLaps` | All-time career fastest laps. | `integer` | `1` | No (0%) | Attribute | Count | Career-wide. |
| 29 | `totalSprintRaceStarts` | All-time career Sprint starts. | `integer` | `27` | No (0%) | Attribute | Count | Career-wide. |
| 30 | `totalSprintRaceWins` | All-time career Sprint wins. | `integer` | `0` | No (0%) | Attribute | Count | Career-wide. |
| 31 | `totalDriverOfTheDay` | All-time career Driver of the Day awards. | `integer` | `4` | No (0%) | Attribute | Count | Career-wide. |
| 32 | `totalGrandSlams` | All-time career Grand Slams (pole, win, fastest lap, led all laps). | `integer` | `0` | No (0%) | Attribute | Count | Career-wide. |

### Collection: `constructors` (23 rows, 22 fields)

| # | Field Name | Meaning | Observed Type | Example | Nulls Occur? | Key Role | Unit | Limitation / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `id` | Unique slug or integer identifier for the record. | `string` | `alfa-romeo` | No (0%) | Primary Key | — | Immutable identifier used for joins. |
| 2 | `name` | Common display name. | `string` | `Alfa Romeo` | No (0%) | Attribute | — | May reflect current/latest branding. |
| 3 | `fullName` | Official full name. | `string` | `Alfa Romeo Racing` | No (0%) | Attribute | — | May be longer than display name. |
| 4 | `countryId` | Reference to country. | `string` | `italy` | No (0%) | Foreign Key (countries) | — | Country table excluded from 9 core collections; slug is self-explanatory. |
| 5 | `bestChampionshipPosition` | All-time best Constructors' Championship finish. | `integer` | `6` | No (0%) | Attribute | Rank | All-time constructor history. |
| 6 | `bestStartingGridPosition` | All-time best grid position. | `integer` | `1` | No (0%) | Attribute | Rank | All-time constructor history. |
| 7 | `bestRaceResult` | All-time best Grand Prix finish. | `integer` | `1` | No (0%) | Attribute | Rank | All-time constructor history. |
| 8 | `bestSprintRaceResult` | All-time best Sprint finish. | `integer` | `7` | Yes (8 / 34.78%) | Attribute | Rank | Null if exited before 2021. |
| 9 | `totalChampionshipWins` | All-time Constructors' Championships won. | `integer` | `0` | No (0%) | Attribute | Count | All-time; do NOT use for 2015–2026. |
| 10 | `totalRaceEntries` | All-time race entries. | `integer` | `214` | No (0%) | Attribute | Count | All-time. |
| 11 | `totalRaceStarts` | All-time race starts. | `integer` | `214` | No (0%) | Attribute | Count | All-time. |
| 12 | `totalRaceWins` | All-time Grand Prix wins. | `integer` | `10` | No (0%) | Attribute | Count | All-time. |
| 13 | `total1And2Finishes` | All-time 1-2 finishes. | `integer` | `4` | No (0%) | Attribute | Count | All-time. |
| 14 | `totalRaceLaps` | All-time race laps completed. | `integer` | `20608` | No (0%) | Attribute | Laps | All-time. |
| 15 | `totalPodiums` | All-time podium finishes. | `integer` | `26` | No (0%) | Attribute | Count | All-time. |
| 16 | `totalPodiumRaces` | All-time races with at least one podium. | `integer` | `18` | No (0%) | Attribute | Count | All-time. |
| 17 | `totalPoints` | All-time points scored. | `float` | `199` | No (0%) | Attribute | Points | All-time. |
| 18 | `totalChampionshipPoints` | All-time championship points. | `float` | `199` | No (0%) | Attribute | Points | All-time. |
| 19 | `totalPolePositions` | All-time pole positions. | `integer` | `12` | No (0%) | Attribute | Count | All-time. |
| 20 | `totalFastestLaps` | All-time fastest laps. | `integer` | `16` | No (0%) | Attribute | Count | All-time. |
| 21 | `totalSprintRaceStarts` | All-time Sprint starts. | `integer` | `12` | No (0%) | Attribute | Count | All-time. |
| 22 | `totalSprintRaceWins` | All-time Sprint wins. | `integer` | `0` | No (0%) | Attribute | Count | All-time. |

### Collection: `circuits` (33 rows, 13 fields)

| # | Field Name | Meaning | Observed Type | Example | Nulls Occur? | Key Role | Unit | Limitation / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `id` | Unique slug or integer identifier for the record. | `string` | `austin` | No (0%) | Primary Key | — | Immutable identifier used for joins. |
| 2 | `name` | Common display name. | `string` | `Americas` | No (0%) | Attribute | — | May reflect current/latest branding. |
| 3 | `fullName` | Official full name. | `string` | `Circuit of the Americas` | No (0%) | Attribute | — | May be longer than display name. |
| 4 | `previousNames` | Historical circuit names, if any. | `string` | `Circuit de Catalunya` | Yes (24 / 72.73%) | Attribute | — | 72.73% null. |
| 5 | `type` | Circuit classification (RACE, STREET, ROAD). | `string` | `RACE` | No (0%) | Attribute | — | — |
| 6 | `direction` | Track direction (CLOCKWISE, ANTI_CLOCKWISE). | `string` | `ANTI_CLOCKWISE` | No (0%) | Attribute | — | — |
| 7 | `placeName` | City or region where circuit is located. | `string` | `Austin` | No (0%) | Attribute | — | — |
| 8 | `countryId` | Reference to country. | `string` | `united-states-of-america` | No (0%) | Foreign Key (countries) | — | Country table excluded from 9 core collections; slug is self-explanatory. |
| 9 | `latitude` | Geographic latitude. | `float` | `30.132778` | No (0%) | Attribute | Degrees | — |
| 10 | `longitude` | Geographic longitude. | `float` | `-97.641111` | No (0%) | Attribute | Degrees | — |
| 11 | `length` | Current/latest circuit lap length. | `float` | `5.513` | No (0%) | Attribute | Kilometres | May differ slightly from historical race-year layout. |
| 12 | `turns` | Number of corners on current layout. | `integer` | `20` | No (0%) | Attribute | Count | — |
| 13 | `totalRacesHeld` | All-time F1 Grands Prix held at this circuit. | `integer` | `14` | No (0%) | Attribute | Count | All-time (1950–2026). |

