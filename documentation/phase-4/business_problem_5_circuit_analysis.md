# Business Problem 5: Circuit Characteristics and Their Influence on Race Outcomes

**Status:** Analysis specification prepared; execution against the local MongoDB database is pending. No BP5 findings or chart values are claimed in this document.

**Central Question:** How do circuit characteristics—circuit type, lap length and number of turns—vary across the 2015–2026 F1 calendar, and how are they associated with race outcomes, non-classified results and grid-to-finish position changes?

**Collections:** `races` (256), `race_results` (5,207), `circuits` (33); optionally `qualifying_results` (5,190).

## 1. Why this is a useful business problem

Teams prepare cars and race strategies for circuits with different physical profiles. A circuit's type, lap length and turn count are useful descriptive characteristics for comparing historical performance. The analysis can help frame questions about race preparation, qualifying importance, finishing reliability and where drivers tend to finish relative to their starting grid position.

This dataset does **not** directly record overtaking attempts, aerodynamic difficulty, tyre degradation, setup choices, weather or traffic. Therefore, grid-to-finish position change is only a proxy for net position movement, not a direct count of overtakes. Associations do not establish that a circuit feature caused an outcome.

## 2. Data fields and analytical unit

| Collection | Fields | Meaning |
|---|---|---|
| `races` | `id`, `year`, `round`, `circuitId`, `circuitType`, `courseLength`, `turns`, `distance`, `laps` | One record per Grand Prix; circuit profile and race context |
| `race_results` | `raceId`, `driverId`, `gridPositionNumber`, `positionNumber`, `positionText`, `points` | One driver entry in one Grand Prix |
| `circuits` | `id` and descriptive circuit fields | Circuit reference information |

**Join:** `race_results.raceId` → `races.id`; optionally `races.circuitId` → `circuits.id`.

**Units:** `courseLength` is kilometres per lap; `turns` is a count; `distance` is actual race distance in kilometres.

**Important:** A race-level attribute repeats once per driver when joined to `race_results`. For calendar profile counts, aggregate from `races` alone or deduplicate by race ID. Do not treat each joined driver row as a separate circuit or Grand Prix.

## 3. Four MongoDB aggregation analyses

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

## 4. Required validation before accepting results

1. Confirm all nine collection counts still match the Phase 2 baseline; BP5 itself should not modify any collection.
2. Inspect actual distinct `races.circuitType` values and count null/missing values. Confirm all 256 race records have usable `courseLength` and `turns` or report exceptions.
3. Verify join completeness from `race_results.raceId` to `races.id`; ensure the joined result count equals the number of eligible race-result entries.
4. Reconcile the number of distinct race IDs in joined data with the race calendar. Avoid interpreting driver-entry counts as Grand Prix counts.
5. Review the distribution and sample sizes for course length and turns before interpreting BP5_Q4 bands.
6. Check the mix of seasons and circuits in each group. Repeated venues across years and changes in regulations/cars mean pooled comparisons may conceal era effects.
7. Consider a sensitivity split of 2015–2021 versus 2022–2026 if sample sizes allow. The 2026 season and regulation context should be explicitly acknowledged.
8. Save the exact Compass pipelines, result exports, execution date, counts, and chart source data. Never type illustrative values into charts as if they were query outputs.

## 5. Suggested visualisations

- BP5_Q1: bar chart of Grand Prix count by circuit type; optionally show average turns and lap length separately.
- BP5_Q2: grouped bars for classified-finish and podium rates by circuit type, with driver-entry sample sizes.
- BP5_Q3: diverging bar chart of average net positions gained/lost by circuit type, with a zero reference line and sample sizes.
- BP5_Q4: dot plot or heatmap of average positions gained by lap-length/turn-count group, showing sample sizes.

Generate charts only after executing and validating the real query outputs.

## 6. Potential managerial use (conditional, not findings)

If some circuit profiles consistently show lower classified-finish rates after accounting for season mix, teams could investigate reliability and preparation factors at those venues. If net position movement differs by profile, teams could examine whether qualifying position, pit strategy and race execution deserve different emphasis across venue types. The current dataset cannot isolate the cause or directly measure overtaking difficulty.

## 7. Limitations

- No direct overtaking counts, DRS usage, tyre data, weather, setup, incidents, safety-car exposure, penalties as a unified measure, or car-performance telemetry in these core collections.
- Circuit type, course length and turn count are descriptive features, not complete measures of track difficulty.
- Position movement is a proxy and is influenced by starting position, retirements, strategy and race events.
- Race regulations, car designs, points systems and calendar composition changed during 2015–2026.
- Repeated races at the same venue are not independent circuit designs; distinguish race-level observations from unique circuits.
- Avoid causal language and avoid ranking circuits as inherently easy or difficult from these fields alone.

## 8. Completion status

**Prepared:** Business question, collection/field mapping, four Compass-ready read-only aggregation pipelines, validation checklist, visualisation plan and interpretation safeguards.

**Pending local execution:** Execute all four pipelines in Compass, export actual JSON results, verify denominators and join completeness, generate charts, record evidence, write data-backed findings and recommendations, and update the final report/presentation. Do not mark BP5 as completed until these tasks are evidenced.
