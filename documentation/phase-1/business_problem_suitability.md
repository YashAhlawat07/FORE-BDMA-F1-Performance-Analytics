# Deliverable 6: Business Problem Data Suitability Assessment (2015–2026)

**Scope:** Evaluates whether the 9 filtered F1DB collections (`2015–2026`) support each of the four approved business problems, without performing any Phase 2 analysis.

---

## 1. Business Problem 1: Driver Performance and Consistency Management

- **Required Collections:** `drivers` (59), `race_results` (5,207), `driver_standings` (5,364).
- **Key Fields:**
  - `race_results`: `driverId`, `year`, `round`, `positionNumber`, `positionText`, `points`, `fastestLap`, `pitStops`.
  - `driver_standings`: `driverId`, `year`, `round`, `positionNumber`, `points`, `championshipWon`.
  - `drivers`: `id`, `name`, `abbreviation`, `nationalityCountryId`.
- **Does the Data Support the Question?** **Yes.** Complete 256-race coverage across 2015–2026 allows evaluating finishing positions, points per race, podium/win rates, DNF/reliability rates (`positionText`), and season-over-season trajectories.
- **Data Coverage:** 100% of 2015–2026 Grand Prix races (256 races); 0 orphan `driverId` references.
- **Limitations:**
  - `drivers.totalRaceWins` / `totalPoints` are **all-time career totals** (including pre-2015) and must **not** be used as 2015–2026 metrics; all 2015–2026 metrics must be aggregated from `race_results` and `driver_standings`.
  - Season race counts vary (17 in 2020 vs. 24 in 2024–2025), and fastest-lap bonus points applied only in 2019–2024; `driver_standings.points` also includes Sprint points (2021–2026).
- **What Cannot Be Concluded:** Car performance vs. driver skill cannot be fully separated without controlling for constructor competitiveness; correlation does not prove causation.

---

## 2. Business Problem 2: Constructor Competitiveness

- **Required Collections:** `constructors` (23), `race_results` (5,207), `constructor_standings` (2,599).
- **Key Fields:**
  - `race_results`: `constructorId`, `year`, `round`, `positionNumber`, `positionText`, `points`, `engineManufacturerId`.
  - `constructor_standings`: `constructorId`, `year`, `round`, `positionNumber`, `points`, `championshipWon`.
  - `constructors`: `id`, `name`, `fullName`, `countryId`.
- **Does the Data Support the Question?** **Yes.** Full round-by-round constructor points, wins, podiums, and 1-2 finishes can be computed across all 12 seasons.
- **Data Coverage:** Complete across all 256 races; 0 orphan `constructorId` references.
- **Limitations:**
  - Team rebrandings (e.g., Force India → Racing Point → Aston Martin; Toro Rosso → AlphaTauri → Racing Bulls; Sauber → Alfa Romeo → Kick Sauber) appear as separate `constructorId`s.
  - Major regulation changes (2017, 2022, 2026) reset competitive baselines.
  - `constructors.total*` fields are all-time totals and must not substitute for 2015–2026 aggregations.
- **What Cannot Be Concluded:** Team budgets, cost-cap compliance, profitability, sponsorship ROI, or financial savings **cannot** be inferred from this dataset.

---

## 3. Business Problem 3: Qualifying-to-Race Conversion

- **Required Collections:** `qualifying_results` (5,190), `race_results` (5,207), `races` (256).
- **Key Fields:**
  - `qualifying_results`: `raceId`, `driverId`, `constructorId`, `positionNumber`, `q1Millis`, `q2Millis`, `q3Millis`.
  - `race_results`: `raceId`, `driverId`, `qualificationPositionNumber`, `gridPositionNumber`, `positionNumber`, `positionText`, `positionsGained`.
  - `races`: `id`, `year`, `round`, `circuitId`, `circuitType`, `officialName`.
- **Does the Data Support the Question?** **Yes.** `race_results` directly pairs `qualificationPositionNumber`, `gridPositionNumber`, `positionNumber`, and `positionsGained`, while `qualifying_results` provides Q1/Q2/Q3 lap-time deltas.
- **Data Coverage:** 5,190 qualifying entries vs. 5,207 race entries (minor difference due to drivers who did not participate in qualifying or started from pit lane/reserve).
- **Limitations:**
  - `gridPositionNumber` differs from `qualificationPositionNumber` whenever engine/gearbox grid penalties or pit-lane starts occur.
  - Retirements (`DNF`, 714 rows) have `positionNumber = null` and `positionsGained = null`, so conversion rates must separate classified finishes from mechanical/crash DNFs.
  - `qualifying_results.time` / `timeMillis` are 100% null because modern F1 uses `q1Millis` / `q2Millis` / `q3Millis`.
- **What Cannot Be Concluded:** Overtaking skill alone cannot be isolated from strategy, weather, Safety Cars, or reliability without additional race-context variables.

---

## 4. Business Problem 4: Pit-Stop Operational Efficiency

- **Required Collections:** `pit_stops` (9,117), `races` (256), `drivers` (59), `constructors` (23).
- **Key Fields:**
  - `pit_stops`: `raceId`, `year`, `round`, `driverId`, `constructorId`, `stop`, `lap`, `time`, `timeMillis`.
  - `races`: `id`, `circuitId`, `officialName`.
- **Does the Data Support the Question?** **Partially / With Crucial Caveats.** The dataset supports comparing **pit-lane elapsed times** across drivers, constructors, and seasons, and identifying operational anomalies.
- **Data Coverage:** 9,117 pit-stop records across 2015–2026 with **0 missing values**.
- **Limitations (Critical for Viva):**
  - `timeMillis` measures **total pit-lane transit time** (entry to exit, ~18–28s normal), **NOT stationary tyre-change time** (~2–3s).
  - **477** records exceed 300,000 ms (5 minutes), up to **3,069,017 ms** (51.15 min at 2022 British GP), because red-flag race stoppages keep the pit-lane clock running.
  - Pit-lane length and speed limits vary by circuit, so raw times must be compared within-circuit or normalised, and **median** (not mean) must be used alongside explicit outlier filtering (e.g., `timeMillis <= 60000`).
- **What Cannot Be Concluded:** Pit-stop duration alone **does not prove strategic superiority** (e.g., an undercut/overcut or tyre-compound choice cannot be evaluated from pit-lane duration alone, as tyre compound data is not in `pit_stops`).
