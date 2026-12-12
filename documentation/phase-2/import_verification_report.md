# Phase 2: Import Verification Report

**Database:** `f1_analytics_2015_2026`  
**Evidence File:** [phase2_verification.json](file:///c:/Users/yasha/DBMS-Individual-Assignment-1/project/documentation/phase-2/evidence/phase2_verification.json)  
**Verified via:** `pymongo 4.20.2` and `mongosh 2.3.8`

---

## 1. Document Count Verification

| Collection | Expected Count | Actual Count | Status |
|---|---:|---:|---|
| `drivers` | 59 | 59 | PASS |
| `constructors` | 23 | 23 | PASS |
| `circuits` | 33 | 33 | PASS |
| `races` | 256 | 256 | PASS |
| `race_results` | 5,207 | 5,207 | PASS |
| `qualifying_results` | 5,190 | 5,190 | PASS |
| `pit_stops` | 9,117 | 9,117 | PASS |
| `driver_standings` | 5,364 | 5,364 | PASS |
| `constructor_standings` | 2,599 | 2,599 | PASS |

---

## 2. BSON Field-Type Verification

Representative documents from every collection were inspected after import:
- **Slug Identifiers (`driverId`, `constructorId`, `circuitId`, `grandPrixId`, `drivers.id`, `constructors.id`, `circuits.id`):** Stored as BSON `string` (`str`).
- **Numeric Identifiers (`raceId`, `races.id`, `year`, `round`, `stop`):** Stored as BSON `int` (`int`).
- **Timing & Performance Numerics (`timeMillis`, `q1Millis`, `q2Millis`, `q3Millis`, `laps`, `positionNumber`, `gridPositionNumber`, `positionsGained`):** Stored as BSON `int` (`int`).
- **Decimal Numerics (`points`, `courseLength`, `distance`, `latitude`, `longitude`, `length`):** Stored as BSON `double` (`float`).
- **Booleans (`polePosition`, `fastestLap`, `grandSlam`, `sharedCar`, `championshipWon`, `driversChampionshipDecider`, `constructorsChampionshipDecider`):** Stored as BSON `bool` (`bool`), not text.
- **Dates & Formatted Time Strings (`date`, `dateOfBirth`, `time`, `q1`, `q2`, `q3`):** Preserved as `string` (`YYYY-MM-DD` / `HH:MM:SS.mmm`).

---

## 3. Structural Missingness Verification

Verified directly in MongoDB (`f1_analytics_2015_2026`) that blank CSV cells were stored as BSON `null` and **never** converted to `0`:
- `race_results` with `positionNumber: null`: **778** (`positionNumber: 0`: **0**)
- `race_results` with `points: null`: **2,647** (`points: 0`: **0**)
- `qualifying_results` with `q2Millis: null`: **1,376**
- `qualifying_results` with `q3Millis: null`: **2,697**

---

## 4. Duplicate Validation

All 9 collections passed unique index creation with **0** duplicate key errors, confirming 0 duplicate documents.
