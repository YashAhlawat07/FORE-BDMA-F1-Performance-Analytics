# Business Problem 5: Circuit Characteristics and Race Preparation

**Status:** Executed and analytically validated against the local MongoDB source; the same nine-collection dataset was subsequently transferred to Atlas and verified document-for-document. Results below are descriptive, not causal.

**Central Question:** How do circuit characteristics—circuit type, lap length and number of turns—vary across the 2015–2026 F1 calendar, and how are they associated with race outcomes, non-classified results and grid-to-finish position changes?

**Collections:** `races` (256), `race_results` (5,207), `circuits` (33); optionally `qualifying_results` (5,190).

## 1. Managerial problem and decision supported

**Managerial challenge:** Teams prepare for venues with different circuit layouts and physical characteristics. They need to understand how historical finishing reliability and grid-to-finish movement vary across those venue profiles when planning race preparation.

**Decision supported:** Use circuit type, lap length and turn count as descriptive context when reviewing historical outcomes, reliability and race execution. The analysis can inform questions for further investigation; it cannot prescribe a setup or prove that a circuit feature caused a result.

## 2. Why this is a useful business problem

Teams prepare cars and race strategies for circuits with different physical profiles. A circuit's type, lap length and turn count are useful descriptive characteristics for comparing historical performance. The analysis can help frame questions about race preparation, qualifying importance, finishing reliability and where drivers tend to finish relative to their starting grid position.

This dataset does **not** directly record overtaking attempts, aerodynamic difficulty, tyre degradation, setup choices, weather or traffic. Therefore, grid-to-finish position change is only a proxy for net position movement, not a direct count of overtakes. Associations do not establish that a circuit feature caused an outcome.

## 3. Data fields and analytical unit

| Collection | Fields | Meaning |
|---|---|---|
| `races` | `id`, `year`, `round`, `circuitId`, `circuitType`, `courseLength`, `turns`, `distance`, `laps` | One record per Grand Prix; circuit profile and race context |
| `race_results` | `raceId`, `driverId`, `gridPositionNumber`, `positionNumber`, `positionText`, `points` | One driver entry in one Grand Prix |
| `circuits` | `id` and descriptive circuit fields | Circuit reference information |

**Join:** `race_results.raceId` → `races.id`; optionally `races.circuitId` → `circuits.id`.

**Units:** `courseLength` is kilometres per lap; `turns` is a count; `distance` is actual race distance in kilometres.

**Important:** A race-level attribute repeats once per driver when joined to `race_results`. For calendar profile counts, aggregate from `races` alone or deduplicate by race ID. Do not treat each joined driver row as a separate circuit or Grand Prix.

## 4. Four MongoDB aggregation analyses

Run each pipeline in MongoDB Compass → database `f1_analytics_2015_2026` → Aggregations. These pipelines are intentionally read-only.

### BP5_Q1 — Circuit profile and calendar distribution

**Question:** What circuit types appear in the period, how many Grands Prix were held on each, and what are their typical track lengths and turn counts?

**Collection:** `races`

```javascript
[
  {
    $match: {
      year: { $gte: 2015, $lte: 2026 },
      circuitType: { $type: "string" },
      courseLength: { $type: "number" },
      turns: { $type: "number" }
    }
  },
  {
    $group: {
      _id: "$circuitType",
      grandPrixCount: { $sum: 1 },
      uniqueCircuits: { $addToSet: "$circuitId" },
      averageLapLengthKm: { $avg: "$courseLength" },
      minLapLengthKm: { $min: "$courseLength" },
      maxLapLengthKm: { $max: "$courseLength" },
      averageTurns: { $avg: "$turns" },
      minTurns: { $min: "$turns" },
      maxTurns: { $max: "$turns" }
    }
  },
  {
    $project: {
      _id: 0,
      circuitType: "$_id",
      grandPrixCount: 1,
      uniqueCircuitCount: { $size: "$uniqueCircuits" },
      averageLapLengthKm: { $round: ["$averageLapLengthKm", 3] },
      minLapLengthKm: 1,
      maxLapLengthKm: 1,
      averageTurns: { $round: ["$averageTurns", 2] },
      minTurns: 1,
      maxTurns: 1
    }
  },
  { $sort: { grandPrixCount: -1 } }
]
```

**Interpretation:** Describes calendar composition, not driver performance. Report actual distinct values and counts; do not assume there are only two circuit types.

### BP5_Q2 — Driver race outcomes by circuit type

**Question:** How do finishing, podium, points-scoring and non-classified rates vary across circuit types?

**Collection:** `race_results`, joined to `races`.

```javascript
[
  {
    $lookup: {
      from: "races",
      localField: "raceId",
      foreignField: "id",
      as: "race"
    }
  },
  { $unwind: "$race" },
  {
    $match: {
      "race.year": { $gte: 2015, $lte: 2026 },
      "race.circuitType": { $type: "string" }
    }
  },
  {
    $group: {
      _id: "$race.circuitType",
      driverEntries: { $sum: 1 },
      classifiedFinishes: {
        $sum: { $cond: [{ $isNumber: "$positionNumber" }, 1, 0] }
      },
      podiumFinishes: {
        $sum: {
          $cond: [
            { $and: [{ $isNumber: "$positionNumber" }, { $lte: ["$positionNumber", 3] }] },
            1, 0
          ]
        }
      },
      pointsScoringEntries: {
        $sum: {
          $cond: [{ $gt: [{ $ifNull: ["$points", 0] }, 0] }, 1, 0]
        }
      },
      nonClassifiedEntries: {
        $sum: { $cond: [{ $eq: [{ $type: "$positionNumber" }, "null"] }, 1, 0] }
      },
      totalPoints: { $sum: { $ifNull: ["$points", 0] } }
    }
  },
  {
    $project: {
      _id: 0,
      circuitType: "$_id",
      driverEntries: 1,
      classifiedFinishes: 1,
      classifiedFinishRatePct: {
        $round: [{ $multiply: [{ $divide: ["$classifiedFinishes", "$driverEntries"] }, 100] }, 2]
      },
      podiumFinishes: 1,
      podiumRatePct: {
        $round: [{ $multiply: [{ $divide: ["$podiumFinishes", "$driverEntries"] }, 100] }, 2]
      },
      pointsScoringEntries: 1,
      pointsScoringRatePct: {
        $round: [{ $multiply: [{ $divide: ["$pointsScoringEntries", "$driverEntries"] }, 100] }, 2]
      },
      nonClassifiedEntries: 1,
      totalPoints: 1
    }
  },
  { $sort: { driverEntries: -1 } }
]
```

**Denominator:** All driver result entries joined to races with a non-null string `circuitType`. A null numeric finish is treated as non-classified for this broad measure; inspect `positionText` separately if distinguishing DNF, DNS, DSQ and NC is important. Points are influenced by historical scoring-system changes and are not directly comparable without qualification.

### BP5_Q3 — Net grid-to-finish position movement by circuit type

**Question:** How much net position movement is observed between actual starting grid and classified finish across circuit types?

**Collection:** `race_results`, joined to `races`.

```javascript
[
  {
    $lookup: {
      from: "races",
      localField: "raceId",
      foreignField: "id",
      as: "race"
    }
  },
  { $unwind: "$race" },
  {
    $match: {
      "race.year": { $gte: 2015, $lte: 2026 },
      "race.circuitType": { $type: "string" },
      gridPositionNumber: { $gt: 0 },
      positionNumber: { $gt: 0 }
    }
  },
  {
    $addFields: {
      positionsGained: { $subtract: ["$gridPositionNumber", "$positionNumber"] }
    }
  },
  {
    $group: {
      _id: "$race.circuitType",
      classifiedStarts: { $sum: 1 },
      averageGridPosition: { $avg: "$gridPositionNumber" },
      averageFinishPosition: { $avg: "$positionNumber" },
      averagePositionsGained: { $avg: "$positionsGained" },
      medianPositionsGained: { $median: { input: "$positionsGained" } },
      entriesGainingPlaces: { $sum: { $cond: [{ $gt: ["$positionsGained", 0] }, 1, 0] } },
      entriesLosingPlaces: { $sum: { $cond: [{ $lt: ["$positionsGained", 0] }, 1, 0] } },
      entriesNoChange: { $sum: { $cond: [{ $eq: ["$positionsGained", 0] }, 1, 0] } }
    }
  },
  {
    $project: {
      _id: 0,
      circuitType: "$_id",
      classifiedStarts: 1,
      averageGridPosition: { $round: ["$averageGridPosition", 2] },
      averageFinishPosition: { $round: ["$averageFinishPosition", 2] },
      averagePositionsGained: { $round: ["$averagePositionsGained", 2] },
      medianPositionsGained: 1,
      entriesGainingPlaces: 1,
      entriesLosingPlaces: 1,
      entriesNoChange: 1
    }
  },
  { $sort: { averagePositionsGained: -1 } }
]
```

**Definition:** `positionsGained = gridPositionNumber - positionNumber`; positive means the driver finished ahead of their starting grid slot. This is net position change, not overtaking count. It is affected by retirements, penalties, pit strategy, safety cars and the starting position distribution. Only entries with numeric grid and classified finish are included.

### BP5_Q4 — Circuit physical profile versus position movement

**Question:** Across individual circuit-race observations, how do lap length and turn count relate descriptively to net grid-to-finish position movement?

**Collection:** `race_results`, joined to `races`. This first version uses transparent broad ranges for track length and turn count; inspect the actual distributions before deciding whether the ranges provide balanced sample sizes.

```javascript
[
  {
    $lookup: {
      from: "races",
      localField: "raceId",
      foreignField: "id",
      as: "race"
    }
  },
  { $unwind: "$race" },
  {
    $match: {
      "race.year": { $gte: 2015, $lte: 2026 },
      gridPositionNumber: { $gt: 0 },
      positionNumber: { $gt: 0 },
      "race.courseLength": { $type: "number" },
      "race.turns": { $type: "number" }
    }
  },
  {
    $addFields: {
      positionsGained: { $subtract: ["$gridPositionNumber", "$positionNumber"] },
      lapLengthBand: {
        $switch: {
          branches: [
            { case: { $lt: ["$race.courseLength", 4.5] }, then: "Under 4.5 km" },
            { case: { $lt: ["$race.courseLength", 5.5] }, then: "4.5–5.49 km" },
            { case: { $lt: ["$race.courseLength", 6.5] }, then: "5.5–6.49 km" }
          ],
          default: "6.5 km or longer"
        }
      },
      turnBand: {
        $switch: {
          branches: [
            { case: { $lte: ["$race.turns", 12] }, then: "12 or fewer" },
            { case: { $lte: ["$race.turns", 18] }, then: "13–18" }
          ],
          default: "19 or more"
        }
      }
    }
  },
  {
    $group: {
      _id: { lapLengthBand: "$lapLengthBand", turnBand: "$turnBand" },
      classifiedStarts: { $sum: 1 },
      raceIds: { $addToSet: "$raceId" },
      averagePositionsGained: { $avg: "$positionsGained" },
      medianPositionsGained: { $median: { input: "$positionsGained" } },
      averageGridPosition: { $avg: "$gridPositionNumber" }
    }
  },
  {
    $project: {
      _id: 0,
      lapLengthBand: "$_id.lapLengthBand",
      turnBand: "$_id.turnBand",
      classifiedStarts: 1,
      grandPrixCount: { $size: "$raceIds" },
      averagePositionsGained: { $round: ["$averagePositionsGained", 2] },
      medianPositionsGained: 1,
      averageGridPosition: { $round: ["$averageGridPosition", 2] }
    }
  },
  { $sort: { lapLengthBand: 1, turnBand: 1 } }
]
```

**Caution:** The bands are provisional descriptive groupings, not official F1 classifications. Review sample sizes and the underlying unique circuit counts. If some groups are sparse, revise the bands based on the observed distribution and document the decision. The result is observational and should not be presented as causal evidence.

## 5. Verified findings from the executed Phase 4 analyses

The four read-only aggregations were executed against the 2015–2026 dataset. The result exports and audit reconciliations are stored under `documentation/phase-4/outputs/`.

### A. Calendar profile by circuit type (BP5_Q1)

| Circuit type | Grands Prix | Unique circuits | Average lap length | Average turns |
|---|---:|---:|---:|---:|
| RACE | 183 | 23 | 5.197 km | 15.75 |
| STREET | 66 | 9 | 5.023 km | 18.68 |
| ROAD | 7 | 1 | 5.848 km | 18.00 |

The ROAD category represents only seven races at one venue, so it is not a broad sample of road circuits.

### B. Outcomes and reliability by circuit type (BP5_Q2)

Rates below use actual starts as the denominator for podium, points-scoring and DNF rates. Actual starts are total entries less DNS and DNP entries.

| Circuit type | Entries | Actual starts | Podium rate of starts | Points-scoring rate of starts | DNF rate of starts | Non-classified rate of entries |
|---|---:|---:|---:|---:|---:|---:|
| RACE | 3,720 | 3,691 | 14.87% | 49.58% | 12.92% | 14.03% |
| STREET | 1,345 | 1,330 | 14.89% | 49.62% | 16.17% | 17.32% |
| ROAD | 142 | 141 | 14.89% | 49.65% | 15.60% | 16.20% |
| **Total** | **5,207** | **5,162** | — | — | **13.83%** | — |

The three circuit types have very similar podium and points-scoring rates in this pooled sample. The higher observed DNF rate for STREET and ROAD categories is descriptive only; circuit type is entangled with venue, season, car regulations and race events.

### C. Net grid-to-finish movement by circuit type (BP5_Q3)

Valid classified starts with numeric grid and finish positions: **4,319** (RACE 3,121; STREET 1,080; ROAD 118). The analysis excludes non-classified entries and classified entries without a numeric grid position.

| Circuit type | Classified starts | Gained places | Lost places | No change | Average positions gained |
|---|---:|---:|---:|---:|---:|
| RACE | 3,121 | 1,669 (53.5%) | 922 (29.5%) | 530 (17.0%) | +0.985 |
| STREET | 1,080 | 593 (54.9%) | 295 (27.3%) | 192 (17.8%) | +1.158 |
| ROAD | 118 | 57 (48.3%) | 44 (37.3%) | 17 (14.4%) | +0.483 |

Positive values indicate finishing ahead of the actual starting grid position. This is net movement among classified finishers, not a count of overtakes; retirements and other race events can affect the sample.

### D. Lap-length and turn-count bands (BP5_Q4)

The bands below are mutually exclusive and exhaustive for the 256 races. DNF rate uses actual starts, consistently with BP5_Q2.

| Lap-length band | Races | Entries | Actual starts | DNF | DNF rate | Average positions gained |
|---|---:|---:|---:|---:|---:|---:|
| Short: under 4.5 km | 76 | 1,546 | 1,538 | 212 | 13.78% | +0.988 |
| Medium: 4.5–5.5 km | 82 | 1,667 | 1,646 | 227 | 13.79% | +1.021 |
| Long: over 5.5 km | 98 | 1,994 | 1,978 | 275 | 13.90% | +1.079 |

| Turn-count band | Races | Entries | Actual starts | DNF | DNF rate | Average positions gained |
|---|---:|---:|---:|---:|---:|---:|
| Low: 14 or fewer | 66 | 1,341 | 1,333 | 174 | 13.05% | +0.954 |
| Medium: 15–18 | 114 | 2,320 | 2,290 | 314 | 13.71% | +1.019 |
| High: 19 or more | 76 | 1,546 | 1,539 | 226 | 14.68% | +1.125 |

Differences in average positions gained across these bands are small. The slightly higher DNF rate in the high-turn group is not evidence that additional turns cause retirements.

### E. Validation and reconciliation

- All nine collection counts reconciled to the Phase 2 baseline: **27,848 documents**.
- The race-results-to-races join returned zero orphan references.
- All 256 race records had usable circuit type, lap length and turn count for the analysis.
- BP5_Q2 actual starts reconcile to **5,162** (5,207 entries less 43 DNS and 2 DNP).
- BP5_Q3 movement categories reconcile to all **4,319** eligible classified starts.
- The initial BP5_Q4 DNF denominator mismatch was corrected: all DNF rates now use actual starts, not total entries.
- The six generated charts were checked against their JSON source outputs; no manually typed chart values were used.

## 6. Required validation and audit results

1. Confirm all nine collection counts still match the Phase 2 baseline; BP5 itself should not modify any collection.
2. Inspect actual distinct `races.circuitType` values and count null/missing values. Confirm all 256 race records have usable `courseLength` and `turns` or report exceptions.
3. Verify join completeness from `race_results.raceId` to `races.id`; ensure the joined result count equals the number of eligible race-result entries.
4. Reconcile the number of distinct race IDs in joined data with the race calendar. Avoid interpreting driver-entry counts as Grand Prix counts.
5. Review the distribution and sample sizes for course length and turns before interpreting BP5_Q4 bands.
6. Check the mix of seasons and circuits in each group. Repeated venues across years and changes in regulations/cars mean pooled comparisons may conceal era effects.
7. Consider a sensitivity split of 2015–2021 versus 2022–2026 if sample sizes allow. The 2026 season and regulation context should be explicitly acknowledged.
8. Save the exact Compass pipelines, result exports, execution date, counts, and chart source data. Never type illustrative values into charts as if they were query outputs.

## 7. Suggested visualisations

- BP5_Q1: bar chart of Grand Prix count by circuit type; optionally show average turns and lap length separately.
- BP5_Q2: grouped bars for classified-finish and podium rates by circuit type, with driver-entry sample sizes.
- BP5_Q3: diverging bar chart of average net positions gained/lost by circuit type, with a zero reference line and sample sizes.
- BP5_Q4: dot plot or heatmap of average positions gained by lap-length/turn-count group, showing sample sizes.

Generate charts only after executing and validating the real query outputs.

## 8. Managerial interpretation and recommendations

If some circuit profiles consistently show lower classified-finish rates after accounting for season mix, teams could investigate reliability and preparation factors at those venues. If net position movement differs by profile, teams could examine whether qualifying position, pit strategy and race execution deserve different emphasis across venue types. The current dataset cannot isolate the cause or directly measure overtaking difficulty.

## 9. Limitations

- No direct overtaking counts, DRS usage, tyre data, weather, setup, incidents, safety-car exposure, penalties as a unified measure, or car-performance telemetry in these core collections.
- Circuit type, course length and turn count are descriptive features, not complete measures of track difficulty.
- Position movement is a proxy and is influenced by starting position, retirements, strategy and race events.
- Race regulations, car designs, points systems and calendar composition changed during 2015–2026.
- Repeated races at the same venue are not independent circuit designs; distinguish race-level observations from unique circuits.
- Avoid causal language and avoid ranking circuits as inherently easy or difficult from these fields alone.

## 10. Completion status

**Completed:** Four read-only aggregation analyses executed and exported; counts, joins, denominators, status categories, bands and chart source data reconciled. The corrected DNF denominator is actual starts (entries less DNS and DNP). BP5 is analytically validated and ready for group review.

**Remaining presentation work:** Review the charts and findings with the group, then incorporate the approved interpretation into the final report and Atlas Charts dashboard. The database was not modified by the BP5 analysis.
