# Phase 2: MongoDB Compass Inspection & Usage Guide

Because the database `f1_analytics_2015_2026` was populated locally with verified BSON types and indexes on `mongodb://127.0.0.1:27017`, follow these steps to inspect everything in **MongoDB Compass**:

---

## 1. Connect to Local MongoDB Server
1. Ensure `mongod.exe` is running against `.mongo-data` on port `27017`.
2. Open **MongoDB Compass**.
3. In **New Connection**, enter URI:
   `mongodb://127.0.0.1:27017`
4. Click **Connect**.

---

## 2. Verify Database, Collections & Counts
1. In the left sidebar, expand **`f1_analytics_2015_2026`**.
2. Confirm all **9 collections** appear with exact counts:
   - `circuits` (33), `constructors` (23), `constructor_standings` (2,599), `drivers` (59), `driver_standings` (5,364), `pit_stops` (9,117), `qualifying_results` (5,190), `races` (256), `race_results` (5,207).

---

## 3. Inspect Document Types & Null Preservation
1. Open **`race_results`** → **Documents** tab.
2. Filter `{ positionText: "DNF" }` and click **Find** — verify `positionNumber` is `null` (not `0`).
3. Open **`qualifying_results`** and filter `{ q3Millis: null }` — verify Q2/Q1-eliminated drivers retain `null`.

---

## 4. Inspect Indexes
1. Open any collection (e.g., `pit_stops`) → click the **Indexes** tab.
2. Verify `uniq_pit_race_driver_stop` (`Unique`), `idx_pit_year_constructor`, and `idx_pit_year_race` are listed.

---

## 5. Run the `$lookup` Pipelines in Compass Aggregations Tab
1. Open **`race_results`** → click the **Aggregations** tab → **Add Stage**.
2. Paste the stages from [relationship_validation_report.md](file:///c:/Users/yasha/DBMS-Individual-Assignment-1/project/documentation/phase-2/relationship_validation_report.md) (`$match`, `$lookup`, `$unwind`, `$project`, `$sort`) to view live joined outputs in Compass.
