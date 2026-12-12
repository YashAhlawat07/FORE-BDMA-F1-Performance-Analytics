# Academic Viva Preparation Guide

This guide prepares all five group members to defend the project's MongoDB architecture, data quality decisions, aggregation pipelines, and business insights.

---

## 1. MongoDB Fundamentals & Database Design
1. **Why 9 referenced collections instead of embedding?**  
   Embedding 200+ race results and 400+ pit stops inside `drivers` or `races` would create bloated documents and duplicate constructor/circuit metadata. Referencing lets each CSV import cleanly and join on demand via `$lookup`.
2. **Primary & Compound Indexes:**  
   - Unique single-field: `id` on `drivers`, `constructors`, `circuits`, `races`.
   - Unique compound: `{ raceId: 1, driverId: 1 }` on `race_results`, `qualifying_results`, `driver_standings`; `{ raceId: 1, driverId: 1, stop: 1 }` on `pit_stops`; `{ raceId: 1, constructorId: 1 }` on `constructor_standings`.
   - Supporting indexes on `{ year: 1, driverId: 1 }` and `{ year: 1, constructorId: 1 }` speed up `$match`/`$group`.

## 2. Aggregation Stages & `$lookup`
- **`$match`**: Filters documents early (e.g., `timeMillis <= 60000`, `starts >= 50`).
- **`$group`**: Aggregates rows by key (`driverId`, `{ year, constructorId }`) using `$sum`, `$avg`, `$median`, `$stdDevPop`, `$addToSet`.
- **`$lookup` (Single vs. Two-Field):** Single-field uses `localField`/`foreignField`. Two-field (`race_results` ↔ `qualifying_results`) uses `let: { rId: "$raceId", dId: "$driverId" }` + `pipeline` + `$expr` + `$and`.
- **`$unwind` & `$project`**: Flattens joined arrays and shapes clean output fields with units/rounding.

## 3. Null Handling & Metric Definitions
- **Structural `null`s:** `positionNumber: null` (DNF/DNS/DSQ/NC) is excluded from `avgFinishPos` and `positionsGained`—never replaced with `0`. `points: null` is handled via `$ifNull: ["$points", 0]` only inside sum aggregations.
- **`qualificationPositionNumber` vs. `gridPositionNumber`:** Saturday qualifying rank vs. Sunday actual starting slot after grid penalties.
- **`race_results.points` vs. `driver_standings.points`:** Single Grand Prix points vs. cumulative season total (which includes Sprint points).
- **`pit_stops.timeMillis`:** Total pit-lane elapsed time (entry to exit), **not** stationary tyre-change time. Primary filter `<= 60000` + **median** avoids 4x–6x red-flag mean skew.

## 4. Role-Specific Questions (By Proposed Responsibility)
- **Yash Ahlawat (Design & Integration):** How did you verify 0 orphan references across 14 FKs, and why did you choose referencing over embedding?
- **Bhanu Priya (Source & Dictionary):** What is the difference between `gapMillis` and `intervalMillis`, and why is `qualifying_results.time` 100% null?
- **Saahil Srivastava (Data Quality):** Why were `> 60s` pit stops retained instead of deleted, and how did you validate composite keys?
- **Shreya Khandelwal (Queries & Outputs):** Walk through how `BP3_Q1` joins `race_results` and `qualifying_results` on both `raceId` and `driverId`.
- **Arpit Ganotra (Insights & Recommendations):** What is the difference between a finding, an interpretation, and a recommendation, and what can this dataset *not* establish (e.g., team budgets, causation)?
