# Phase 2: Database Implementation Report

**Project:** Formula 1 Performance Analytics: Driver, Constructor and Race Strategy Analysis  
**Database:** `f1_analytics_2015_2026`  
**Server:** MongoDB Community Server `8.0.4` (`127.0.0.1:27017`, `--dbpath .mongo-data`)  
**Source Data:** `project/data/processed/2015-2026/` (F1DB `v2026.23.0`, CC BY 4.0)  
**Raw Data Status:** `project/data/raw/f1db-csv/` untouched (read-only)  
**Git Status:** Zero Git operations performed.

---

## 1. Implementation Method & Justification

1. **Server Startup:** Local MongoDB `mongod.exe` (`tools/mongodb/mongodb-win32-x86_64-windows-8.0.4/bin/mongod.exe`) was not running at the start of Phase 2 (`ECONNREFUSED 127.0.0.1:27017`). With explicit user authorisation (Option B), it was started locally against `.mongo-data`.
2. **Import Execution:** Because `mongoimport.exe` is not included in `tools/mongodb/` and MongoDB Compass is a desktop GUI, a minimal, reproducible Python script ([phase2_import_and_validate.py](file:///c:/Users/yasha/DBMS-Individual-Assignment-1/project/scripts/phase2_import_and_validate.py)) using `pymongo 4.20.2` was authorised to import all 9 processed CSVs with explicit BSON typing and preserved `null` values.
3. **Database & Collections Created:** `f1_analytics_2015_2026` was created cleanly alongside existing databases without modifying `d2c_store_a1`.

---

## 2. Implemented Collection Architecture

| # | Collection | Source CSV | Expected Docs | Actual Docs | Status |
|---|---|---|---:|---:|---|
| 1 | `drivers` | `f1db-drivers.csv` | 59 | **59** | PASS |
| 2 | `constructors` | `f1db-constructors.csv` | 23 | **23** | PASS |
| 3 | `circuits` | `f1db-circuits.csv` | 33 | **33** | PASS |
| 4 | `races` | `f1db-races.csv` | 256 | **256** | PASS |
| 5 | `race_results` | `f1db-races-race-results.csv` | 5,207 | **5,207** | PASS |
| 6 | `qualifying_results` | `f1db-races-qualifying-results.csv` | 5,190 | **5,190** | PASS |
| 7 | `pit_stops` | `f1db-races-pit-stops.csv` | 9,117 | **9,117** | PASS |
| 8 | `driver_standings` | `f1db-races-driver-standings.csv` | 5,364 | **5,364** | PASS |
| 9 | `constructor_standings` | `f1db-races-constructor-standings.csv` | 2,599 | **2,599** | PASS |

**Total Documents Imported:** **27,848** across 9 collections.

---

## 3. Preserved Analytical Rules

- All **9,117** `pit_stops` records are retained (`timeMillis > 60000` is preserved as an unusually long-duration flag for Phase 2/3 filtering, never deleted).
- All structural `null` values (`positionNumber`, `points`, `q2Millis`, `q3Millis`, etc.) are stored as BSON `null` rather than `0` or `""`.
- Career totals (`drivers.total*`, `constructors.total*`) remain intact as reference metadata and will not be used as `2015–2026` metrics.
