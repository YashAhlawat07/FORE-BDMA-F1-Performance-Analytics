# Phase 2: Relationship Validation Report

**Database:** `f1_analytics_2015_2026`  
**Evidence:** [phase2_verification.json](file:///c:/Users/yasha/DBMS-Individual-Assignment-1/project/documentation/phase-2/evidence/phase2_verification.json)

---

## 1. Foreign-Key Validation via MongoDB `$lookup`

All **14** required foreign-key relationships were tested inside MongoDB using `$lookup` + `$match: { matched: { $size: 0 } }`:

| # | Relationship Checked | Documents Checked | Orphan Documents | Status |
|---|---|---:|---:|---|
| 1 | `races.circuitId` → `circuits.id` | 256 | 0 | **PASS** |
| 2 | `race_results.raceId` → `races.id` | 5,207 | 0 | **PASS** |
| 3 | `race_results.driverId` → `drivers.id` | 5,207 | 0 | **PASS** |
| 4 | `race_results.constructorId` → `constructors.id` | 5,207 | 0 | **PASS** |
| 5 | `qualifying_results.raceId` → `races.id` | 5,190 | 0 | **PASS** |
| 6 | `qualifying_results.driverId` → `drivers.id` | 5,190 | 0 | **PASS** |
| 7 | `qualifying_results.constructorId` → `constructors.id` | 5,190 | 0 | **PASS** |
| 8 | `pit_stops.raceId` → `races.id` | 9,117 | 0 | **PASS** |
| 9 | `pit_stops.driverId` → `drivers.id` | 9,117 | 0 | **PASS** |
| 10 | `pit_stops.constructorId` → `constructors.id` | 9,117 | 0 | **PASS** |
| 11 | `driver_standings.raceId` → `races.id` | 5,364 | 0 | **PASS** |
| 12 | `driver_standings.driverId` → `drivers.id` | 5,364 | 0 | **PASS** |
| 13 | `constructor_standings.raceId` → `races.id` | 2,599 | 0 | **PASS** |
| 14 | `constructor_standings.constructorId` → `constructors.id` | 2,599 | 0 | **PASS** |

---

## 2. Single-Field `$lookup` Demonstration (`race_results` + `drivers` + `races`)

### Pipeline (2015 Round 1 Top 3 Finishers)
```javascript
[
  { $match: { raceId: 917, positionNumber: { $lte: 3 } } },
  { $lookup: { from: "drivers", localField: "driverId", foreignField: "id", as: "driver" } },
  { $unwind: "$driver" },
  { $lookup: { from: "races", localField: "raceId", foreignField: "id", as: "race" } },
  { $unwind: "$race" },
  { $project: { _id: 0, race: "$race.officialName", positionNumber: 1, driverName: "$driver.name", constructorId: 1, points: 1 } },
  { $sort: { positionNumber: 1 } }
]
```

### Verified Output
- `1` — **Lewis Hamilton** (`mercedes`, `25` pts) — *2015 Formula 1 Rolex Australian Grand Prix*
- `2` — **Nico Rosberg** (`mercedes`, `18` pts) — *2015 Formula 1 Rolex Australian Grand Prix*
- `3` — **Sebastian Vettel** (`ferrari`, `15` pts) — *2015 Formula 1 Rolex Australian Grand Prix*

---

## 3. Two-Field `$lookup` Pipeline (`race_results` + `qualifying_results` on `raceId` AND `driverId`)

### Why Two Fields?
Matching only on `driverId` would return *every* qualifying session of that driver across all 256 races. To match the exact qualifying session for the same race, we use a `$lookup` sub-pipeline with `let` and `$expr`.

### Pipeline
```javascript
[
  { $match: { raceId: 917, positionNumber: { $lte: 5 } } },
  {
    $lookup: {
      from: "qualifying_results",
      let: { rId: "$raceId", dId: "$driverId" },
      pipeline: [
        { $match: { $expr: { $and: [ { $eq: ["$raceId", "$$rId"] }, { $eq: ["$driverId", "$$dId"] } ] } } },
        { $project: { _id: 0, qualPos: "$positionNumber", q3: 1, q3Millis: 1 } }
      ],
      as: "qual"
    }
  },
  { $unwind: { path: "$qual", preserveNullAndEmptyArrays: true } },
  { $project: { _id: 0, raceId: 1, driverId: 1, qualPos: "$qual.qualPos", gridPos: "$gridPositionNumber", racePos: "$positionNumber", positionsGained: 1, q3: "$qual.q3" } },
  { $sort: { racePos: 1 } }
]
```

### Beginner-Friendly Viva Explanation
1. **`$match`:** Filters `race_results` to Race `917` (Top 5 finishers) so the join runs fast.
2. **`let: { rId: "$raceId", dId: "$driverId" }`:** Saves the current race result's `raceId` and `driverId` into temporary variables `$$rId` and `$$dId`.
3. **`pipeline` inside `$lookup`:** Looks inside `qualifying_results` and keeps only the single document where **both** `raceId == $$rId` AND `driverId == $$dId`.
4. **`$unwind` (`preserveNullAndEmptyArrays: true`):** Flattens the 1-element `qual` array into an object while keeping the race result even if a driver had no qualifying entry.
5. **`$project` & `$sort`:** Shows qualifying rank, grid slot, race finish, and net `positionsGained` side-by-side.

### Verified Output (Race `917`, Top 5)
| `driverId` | `qualPos` | `gridPos` | `racePos` | `positionsGained` | `q3` |
|---|---:|---:|---:|---:|---|
| `lewis-hamilton` | 1 | 1 | 1 | 0 | `1:26.327` |
| `nico-rosberg` | 2 | 2 | 2 | 0 | `1:26.921` |
| `sebastian-vettel` | 4 | 4 | 3 | 1 | `1:27.757` |
| `felipe-massa` | 3 | 3 | 4 | -1 | `1:27.718` |
| `felipe-nasr` | 11 | 10 | 5 | 5 | `null` *(eliminated in Q2)* |
