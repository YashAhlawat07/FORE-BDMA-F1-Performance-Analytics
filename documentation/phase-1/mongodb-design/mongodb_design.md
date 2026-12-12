# Deliverable 5: Proposed MongoDB Database Design (2015–2026)

**Target Tooling:** MongoDB Community Server + **MongoDB Compass** (GUI)  
**Proposed Database Name:** `f1_analytics_2015_2026` *(design only — not created in Phase 1)*  
**Core Collections:** 9 referenced collections imported directly from `project/data/processed/2015-2026/`

---

## 1. Design Philosophy: Embedding vs. Referencing (Beginner Guide)

In MongoDB, there are two ways to connect related data:

1. **Embedded Documents:** Storing child records inside a parent document (e.g., putting an array of all 256+ race results inside a single `driver` document).
   - **Why we AVOID massive embedding here:** Active drivers like Lewis Hamilton or Max Verstappen have 200+ race results, 200+ qualifying results, and 400+ pit stops. Embedding thousands of race/pit-stop rows inside `drivers` or `races` would create bloated documents, duplicate constructor/circuit data, and make cross-entity queries (like comparing all teams' pit stops in a season) awkward in MongoDB Compass.
2. **Referenced Documents (Chosen Approach):** Keeping each of the 9 entities in its own clean collection and linking them via meaningful string/integer IDs (`driverId`, `constructorId`, `raceId`, `circuitId`), then joining them on demand using MongoDB's `$lookup` aggregation stage.
   - **Why this is ideal for MongoDB Compass:**
     - Each filtered CSV imports **1-to-1** into its own MongoDB collection using Compass's built-in **Import CSV** wizard—no complex pre-nesting scripts required.
     - Zero data duplication across entities.
     - Easy to index (`raceId`, `driverId`, `constructorId`, `year`) and query with `$match`, `$group`, `$sort`, and `$lookup` in Compass's Aggregation Pipeline Builder.

---

## 2. Collection-by-Collection Architecture

| # | Collection | Source CSV | Rows | Primary Identifier | Reference Fields (FKs) | Relationship & Design Decision |
|---|---|---|---:|---|---|---|
| 1 | `drivers` | `f1db-drivers.csv` | 59 | `id` (unique) | — | **Reference Master:** 1 doc per driver; referenced by `race_results`, `qualifying_results`, `pit_stops`, `driver_standings`. |
| 2 | `constructors` | `f1db-constructors.csv` | 23 | `id` (unique) | — | **Reference Master:** 1 doc per team; referenced by `race_results`, `qualifying_results`, `pit_stops`, `constructor_standings`. |
| 3 | `circuits` | `f1db-circuits.csv` | 33 | `id` (unique) | — | **Reference Master:** 1 doc per track; referenced by `races.circuitId`. |
| 4 | `races` | `f1db-races.csv` | 256 | `id` (unique) | `circuitId` → `circuits.id` | **Event Master:** 1 doc per Grand Prix; referenced by all 5 race-fact collections. |
| 5 | `race_results` | `f1db-races-race-results.csv` | 5,207 | `(raceId, driverId)` | `raceId`, `driverId`, `constructorId` | **Fact Collection:** 1 doc per driver-race entry; kept separate for fast `$group` by driver/constructor/year. |
| 6 | `qualifying_results` | `f1db-races-qualifying-results.csv` | 5,190 | `(raceId, driverId)` | `raceId`, `driverId`, `constructorId` | **Fact Collection:** 1 doc per driver qualifying session; joined to `race_results` on `(raceId, driverId)`. |
| 7 | `pit_stops` | `f1db-races-pit-stops.csv` | 9,117 | `(raceId, driverId, stop)` | `raceId`, `driverId`, `constructorId` | **Fact Collection:** 1 doc per pit stop; kept separate from `race_results` because drivers make 0–6+ stops per race. |
| 8 | `driver_standings` | `f1db-races-driver-standings.csv` | 5,364 | `(raceId, driverId)` | `raceId`, `driverId` | **Snapshot Collection:** Cumulative championship standings after each round. |
| 9 | `constructor_standings` | `f1db-races-constructor-standings.csv` | 2,599 | `(raceId, constructorId)` | `raceId`, `constructorId` | **Snapshot Collection:** Cumulative team standings after each round. |

---

## 3. Illustrative JSON Documents (From Actual Filtered CSVs)

*(Note: When imported via MongoDB Compass, numeric fields are typed as integers/doubles and empty CSV cells are omitted or stored as `null`.)*

### 1. `drivers`
```json
{
  "id": "alexander-albon",
  "name": "Alexander Albon",
  "firstName": "Alexander",
  "lastName": "Albon",
  "fullName": "Alexander Philippe Albon Ansusinha",
  "abbreviation": "ALB",
  "permanentNumber": 23,
  "gender": "MALE",
  "dateOfBirth": "1996-03-23",
  "placeOfBirth": "London",
  "countryOfBirthCountryId": "united-kingdom",
  "nationalityCountryId": "thailand",
  "bestChampionshipPosition": 7,
  "bestStartingGridPosition": 4,
  "bestRaceResult": 3,
  "bestSprintRaceResult": 6,
  "totalChampionshipWins": 0,
  "totalRaceEntries": 152,
  "totalRaceStarts": 149,
  "totalRaceWins": 0,
  "totalPodiums": 2,
  "totalPoints": 318
}
```

### 2. `constructors`
```json
{
  "id": "alfa-romeo",
  "name": "Alfa Romeo",
  "fullName": "Alfa Romeo Racing",
  "countryId": "italy",
  "bestChampionshipPosition": 6,
  "bestStartingGridPosition": 1,
  "bestRaceResult": 1,
  "bestSprintRaceResult": 7,
  "totalChampionshipWins": 0,
  "totalRaceEntries": 214,
  "totalRaceStarts": 214,
  "totalRaceWins": 10,
  "totalPodiums": 26,
  "totalPoints": 199
}
```

### 3. `circuits`
```json
{
  "id": "austin",
  "name": "Americas",
  "fullName": "Circuit of the Americas",
  "type": "RACE",
  "direction": "ANTI_CLOCKWISE",
  "placeName": "Austin",
  "countryId": "united-states-of-america",
  "latitude": 30.132778,
  "longitude": -97.641111,
  "length": 5.513,
  "turns": 20,
  "totalRacesHeld": 14
}
```

### 4. `races`
```json
{
  "id": 917,
  "year": 2015,
  "round": 1,
  "date": "2015-03-15",
  "grandPrixId": "australia",
  "officialName": "2015 Formula 1 Rolex Australian Grand Prix",
  "qualifyingFormat": "KNOCKOUT",
  "circuitId": "melbourne",
  "circuitLayoutId": "melbourne-1",
  "circuitType": "STREET",
  "direction": "CLOCKWISE",
  "courseLength": 5.303,
  "turns": 16,
  "laps": 58,
  "distance": 307.574,
  "driversChampionshipDecider": false,
  "constructorsChampionshipDecider": false
}
```

### 5. `race_results`
```json
{
  "raceId": 917,
  "year": 2015,
  "round": 1,
  "positionDisplayOrder": 1,
  "positionNumber": 1,
  "positionText": "1",
  "driverNumber": 44,
  "driverId": "lewis-hamilton",
  "constructorId": "mercedes",
  "engineManufacturerId": "mercedes",
  "tyreManufacturerId": "pirelli",
  "sharedCar": false,
  "laps": 58,
  "time": "1:31:54.067",
  "timeMillis": 5514067,
  "points": 25,
  "polePosition": true,
  "qualificationPositionNumber": 1,
  "qualificationPositionText": "1",
  "gridPositionNumber": 1,
  "gridPositionText": "1",
  "positionsGained": 0,
  "pitStops": 1,
  "fastestLap": true,
  "grandSlam": false
}
```

### 6. `qualifying_results`
```json
{
  "raceId": 917,
  "year": 2015,
  "round": 1,
  "positionDisplayOrder": 1,
  "positionNumber": 1,
  "positionText": "1",
  "driverNumber": 44,
  "driverId": "lewis-hamilton",
  "constructorId": "mercedes",
  "engineManufacturerId": "mercedes",
  "tyreManufacturerId": "pirelli",
  "q1": "1:28.586",
  "q1Millis": 88586,
  "q2": "1:26.894",
  "q2Millis": 86894,
  "q3": "1:26.327",
  "q3Millis": 86327,
  "laps": 16
}
```

### 7. `pit_stops`
```json
{
  "raceId": 917,
  "year": 2015,
  "round": 1,
  "positionDisplayOrder": 1,
  "positionNumber": 1,
  "positionText": "1",
  "driverNumber": 9,
  "driverId": "marcus-ericsson",
  "constructorId": "sauber",
  "engineManufacturerId": "ferrari",
  "tyreManufacturerId": "pirelli",
  "stop": 1,
  "lap": 1,
  "time": "22.681",
  "timeMillis": 22681
}
```

### 8. `driver_standings`
```json
{
  "raceId": 917,
  "year": 2015,
  "round": 1,
  "positionDisplayOrder": 1,
  "positionNumber": 1,
  "positionText": "1",
  "driverId": "lewis-hamilton",
  "points": 25,
  "championshipWon": false
}
```

### 9. `constructor_standings`
```json
{
  "raceId": 917,
  "year": 2015,
  "round": 1,
  "positionDisplayOrder": 1,
  "positionNumber": 1,
  "positionText": "1",
  "constructorId": "mercedes",
  "engineManufacturerId": "mercedes",
  "points": 43,
  "championshipWon": false
}
```

---

## 4. How the Collections Work Together (Aggregation & `$lookup`)

1. **BP1 (Driver Performance & Consistency):**
   - Start with `race_results`, `$group` by `driverId` (or `{ year, driverId }`) to compute wins, podiums, DNF rates, and average finishing position, then `$lookup` `drivers` (`localField: "driverId"`, `foreignField: "id"`) to attach driver names/nationalities. Join `driver_standings` at the final round of each year for season rankings.
2. **BP2 (Constructor Competitiveness):**
   - Aggregate `race_results` by `{ year, constructorId }`, `$lookup` `constructors` (`id`), and cross-check season totals via `constructor_standings`.
3. **BP3 (Qualifying-to-Race Conversion):**
   - Start with `race_results` (which already contains `qualificationPositionNumber`, `gridPositionNumber`, `positionNumber`, and `positionsGained`), or `$lookup` `qualifying_results` on `{ raceId, driverId }` when Q1/Q2/Q3 lap-time deltas are needed, plus `races` (`raceId` → `id`) for circuit type.
4. **BP4 (Pit-Stop Operational Efficiency):**
   - Filter `pit_stops` (e.g., excluding red-flag outliers `timeMillis > 60000` in analytical views), `$lookup` `races` (`raceId` → `id`) and `circuits` (`circuitId` → `id`) to account for track pit-lane length, and `$lookup` `constructors` / `drivers` for team/driver comparisons.

---

## 5. Recommended Indexes (For Phase 2 Implementation)

Once approved in Phase 2, create these indexes in MongoDB Compass:
- `drivers`, `constructors`, `circuits`, `races`: unique index on `id`.
- `race_results`, `qualifying_results`, `driver_standings`: compound unique index on `{ raceId: 1, driverId: 1 }`, plus `{ year: 1, driverId: 1 }`.
- `pit_stops`: compound unique index on `{ raceId: 1, driverId: 1, stop: 1 }`, plus `{ year: 1, constructorId: 1 }`.
- `constructor_standings`: compound unique index on `{ raceId: 1, constructorId: 1 }`.
