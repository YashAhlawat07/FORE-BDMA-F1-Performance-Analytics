# BP5 MongoDB Aggregation Query Library

**Database:** `f1_analytics_2015_2026`  
**Execution Script:** [`phase4_bp5_run.py`](../../scripts/phase4/phase4_bp5_run.py)  
**JSON Exports:** [`outputs/circuit_characteristics/`](../../outputs/circuit_characteristics/)

---

## 1. `BP5_Q1_circuit_characteristics` (`races`)
- **Purpose:** Summarise race count, unique circuits, course length (min/avg/max), and turn count (min/avg/max) by `circuitType`.
- **Key Stages:** `$group` (by `$circuitType`, using `$addToSet: "$circuitId"`, `$avg`, `$min`, `$max`) → `$project` (`$size` of unique circuits, `$round`) → `$sort: { racesCount: -1 }`.

## 2. `BP5_Q2_circuit_type_race_outcomes` (`race_results` + `races`)
- **Purpose:** Compare finishing positions, podium rates, points-scoring rates, and explicit non-classified status breakdowns (`DNF`, `DNS`, `DSQ`, `DNP`, `NC`) across circuit types.
- **Key Stages:** `$lookup` (`races`, `raceId` → `id`) → `$unwind` → `$group` (by `$race.circuitType`, separating `starts` from `DNS`/`DNP` and counting each `positionText` status) → `$project` (rates with explicit denominators) → `$sort`.

## 3. `BP5_Q3_circuit_type_position_changes` (`race_results` + `races`)
- **Purpose:** Measure mean and median `positionsGained = gridPositionNumber - positionNumber` and gain/loss/same counts across circuit types.
- **Key Stages:** `$match` (`positionNumber != null` and `gridPositionNumber != null`) → `$lookup` (`races`) → `$unwind` → `$addFields` (`calcGained`) → `$group` (using `$avg` and MongoDB 8.0 `$median`) → `$project` → `$sort`.

## 4. `BP5_Q4A_track_length_bands` & `BP5_Q4B_turn_count_bands` (`race_results` + `races`)
- **Purpose:** Group races into mutually exclusive, numerically ordered track-length bands (`< 4.5 km`, `4.5–5.5 km`, `> 5.5 km`) and turn-count bands (`<= 14`, `15–18`, `>= 19`) to compare `avgPositionsGained`, `avgFinishPos`, and `dnfRatePct` (`dnfCount / actualStarts * 100`, where `actualStarts = totalEntries - dnsCount - dnpCount`).
- **Key Stages:** `$lookup` (`races`) → `$unwind` → `$addFields` (`$switch` for band label + numeric `sortOrder`, `validMove` boolean) → `$group` → `$project` → `$sort: { sortOrder: 1 }` (ensures numerical band order rather than alphabetical).
