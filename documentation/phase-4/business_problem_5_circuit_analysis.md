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

## 4. Four analytical questions and five query outputs

Phase 4 execution was performed by the local read-only analysis script against `f1_analytics_2015_2026`. The pipelines below document the logic for review and manual reproduction in MongoDB Compass; they do not alter collections.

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

### BP5_Q2 — Driver race outcomes and reliability by circuit type

**Question:** How do podium, points-scoring, DNF and non-classified rates vary across circuit types?

**Collection:** `race_results`, joined to `races`.

**Denominator rules:** `actualStarts = driverEntries - dnsCount - dnpCount`. Podium, points-scoring and DNF rates use actual starts. Non-classified rate uses all driver entries. DNF is identified by `positionText: "DNF"`; DNS and DNP are excluded from actual starts, while DSQ and NC remain in the starts denominator, matching the executed analysis.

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
      dnsCount: { $sum: { $cond: [{ $eq: ["$positionText", "DNS"] }, 1, 0] } },
      dnpCount: { $sum: { $cond: [{ $eq: ["$positionText", "DNP"] }, 1, 0] } },
      dnfCount: { $sum: { $cond: [{ $eq: ["$positionText", "DNF"] }, 1, 0] } },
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
        $sum: { $cond: [{ $gt: [{ $ifNull: ["$points", 0] }, 0] }, 1, 0] }
      },
      nonClassifiedEntries: {
        $sum: { $cond: [{ $eq: [{ $type: "$positionNumber" }, "null"] }, 1, 0] }
      }
    }
  },
  {
    $addFields: {
      actualStarts: { $subtract: ["$driverEntries", { $add: ["$dnsCount", "$dnpCount"] }] }
    }
  },
  {
    $project: {
      _id: 0,
      circuitType: "$_id",
      driverEntries: 1,
      actualStarts: 1,
      dnsCount: 1,
      dnpCount: 1,
      dnfCount: 1,
      dnfRatePct: {
        $round: [{ $multiply: [{ $divide: ["$dnfCount", "$actualStarts"] }, 100] }, 2]
      },
      classifiedFinishes: 1,
      podiumFinishes: 1,
      podiumRatePct: {
        $round: [{ $multiply: [{ $divide: ["$podiumFinishes", "$actualStarts"] }, 100] }, 2]
      },
      pointsScoringEntries: 1,
      pointsScoringRatePct: {
        $round: [{ $multiply: [{ $divide: ["$pointsScoringEntries", "$actualStarts"] }, 100] }, 2]
      },
      nonClassifiedEntries: 1,
      nonClassifiedRatePct: {
        $round: [{ $multiply: [{ $divide: ["$nonClassifiedEntries", "$driverEntries"] }, 100] }, 2]
      }
    }
  },
  { $sort: { driverEntries: -1 } }
]
```

**Interpretation:** Circuit-type comparisons are descriptive. A null numeric finish is treated as non-classified for the entry-based non-classified rate; the explicit DNF rate counts only `positionText: "DNF"`. Do not treat the two measures as interchangeable.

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

### BP5_Q4A — Lap-length bands versus DNF rate and net position movement

**Question:** How do actual-start DNF rates and classified grid-to-finish movement vary across short, medium and long lap-length bands?

**Band definitions used in the executed analysis:** Short: `courseLength < 4.5 km`; Medium: `4.5 km <= courseLength <= 5.5 km`; Long: `courseLength > 5.5 km`.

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
      "race.courseLength": { $type: "number" }
    }
  },
  {
    $addFields: {
      lapLengthBand: {
        $switch: {
          branches: [
            { case: { $lt: ["$race.courseLength", 4.5] }, then: "Short: under 4.5 km" },
            { case: { $lte: ["$race.courseLength", 5.5] }, then: "Medium: 4.5–5.5 km" }
          ],
          default: "Long: over 5.5 km"
        }
      },
      bandOrder: {
        $switch: {
          branches: [
            { case: { $lt: ["$race.courseLength", 4.5] }, then: 1 },
            { case: { $lte: ["$race.courseLength", 5.5] }, then: 2 }
          ],
          default: 3
        }
      },
      positionsGained: {
        $cond: [
          { $and: [{ $gt: ["$gridPositionNumber", 0] }, { $gt: ["$positionNumber", 0] }] },
          { $subtract: ["$gridPositionNumber", "$positionNumber"] },
          null
        ]
      }
    }
  },
  {
    $group: {
      _id: "$lapLengthBand",
      bandOrder: { $first: "$bandOrder" },
      raceIds: { $addToSet: "$raceId" },
      driverEntries: { $sum: 1 },
      actualStarts: {
        $sum: { $cond: [{ $in: ["$positionText", ["DNS", "DNP"]] }, 0, 1] }
      },
      dnfCount: { $sum: { $cond: [{ $eq: ["$positionText", "DNF"] }, 1, 0] } },
      classifiedStarts: {
        $sum: {
          $cond: [
            { $and: [{ $gt: ["$gridPositionNumber", 0] }, { $gt: ["$positionNumber", 0] }] },
            1, 0
          ]
        }
      },
      averagePositionsGained: { $avg: "$positionsGained" }
    }
  },
  {
    $project: {
      _id: 0,
      lapLengthBand: "$_id",
      bandOrder: 1,
      grandPrixCount: { $size: "$raceIds" },
      driverEntries: 1,
      actualStarts: 1,
      dnfCount: 1,
      dnfRatePct: {
        $round: [{ $multiply: [{ $divide: ["$dnfCount", "$actualStarts"] }, 100] }, 2]
      },
      classifiedStarts: 1,
      averagePositionsGained: { $round: ["$averagePositionsGained", 3] }
    }
  },
  { $sort: { bandOrder: 1 } }
]
```

### BP5_Q4B — Turn-count bands versus DNF rate and net position movement

**Question:** How do actual-start DNF rates and classified grid-to-finish movement vary across low-, medium- and high-turn circuits?

**Band definitions used in the executed analysis:** Low: `turns <= 14`; Medium: `15 <= turns <= 18`; High: `turns >= 19`.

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
      "race.turns": { $type: "number" }
    }
  },
  {
    $addFields: {
      turnBand: {
        $switch: {
          branches: [
            { case: { $lte: ["$race.turns", 14] }, then: "Low: 14 or fewer" },
            { case: { $lte: ["$race.turns", 18] }, then: "Medium: 15–18" }
          ],
          default: "High: 19 or more"
        }
      },
      bandOrder: {
        $switch: {
          branches: [
            { case: { $lte: ["$race.turns", 14] }, then: 1 },
            { case: { $lte: ["$race.turns", 18] }, then: 2 }
          ],
          default: 3
        }
      },
      positionsGained: {
        $cond: [
          { $and: [{ $gt: ["$gridPositionNumber", 0] }, { $gt: ["$positionNumber", 0] }] },
          { $subtract: ["$gridPositionNumber", "$positionNumber"] },
          null
        ]
      }
    }
  },
  {
    $group: {
      _id: "$turnBand",
      bandOrder: { $first: "$bandOrder" },
      raceIds: { $addToSet: "$raceId" },
      driverEntries: { $sum: 1 },
      actualStarts: {
        $sum: { $cond: [{ $in: ["$positionText", ["DNS", "DNP"]] }, 0, 1] }
      },
      dnfCount: { $sum: { $cond: [{ $eq: ["$positionText", "DNF"] }, 1, 0] } },
      classifiedStarts: {
        $sum: {
          $cond: [
            { $and: [{ $gt: ["$gridPositionNumber", 0] }, { $gt: ["$positionNumber", 0] }] },
            1, 0
          ]
        }
      },
      averagePositionsGained: { $avg: "$positionsGained" }
    }
  },
  {
    $project: {
      _id: 0,
      turnBand: "$_id",
      bandOrder: 1,
      grandPrixCount: { $size: "$raceIds" },
      driverEntries: 1,
      actualStarts: 1,
      dnfCount: 1,
      dnfRatePct: {
        $round: [{ $multiply: [{ $divide: ["$dnfCount", "$actualStarts"] }, 100] }, 2]
      },
      classifiedStarts: 1,
      averagePositionsGained: { $round: ["$averagePositionsGained", 3] }
    }
  },
  { $sort: { bandOrder: 1 } }
]
```

**Interpretation:** These are two separate one-dimensional comparisons, matching the executed BP5_Q4A and BP5_Q4B result tables. They replace the earlier cross-tabulation using provisional bands. Position movement averages include only entries with numeric grid and classified finish; DNF rates use actual starts. These are observational comparisons, not causal effects.

## 5. Verified findings from the executed Phase 4 analyses

The four analytical questions (five output groups, with BP5_Q4 split into Q4A and Q4B) were executed against the 2015–2026 dataset. Verified JSON exports and audit reconciliations are committed under [`outputs/circuit_characteristics/`](../../outputs/circuit_characteristics/), the execution and chart scripts under [`scripts/phase4/`](../../scripts/phase4/), and the six chart images under [`visualisations/charts/`](../../visualisations/charts/).

### A. Calendar profile by circuit type (BP5_Q1)

| Circuit type | Grands Prix | Unique circuits | Average lap length | Average turns |
|---|---:|---:|---:|---:|
| RACE | 183 | 23 | 5.197 km | 15.75 |
| STREET | 66 | 9 | 5.023 km | 18.68 |
| ROAD | 7 | 1 | 5.848 km | 18.00 |

The ROAD category represents only seven races at one venue, so it is not a broad sample of road circuits.

### B. Outcomes and reliability by circuit type (BP5_Q2)

Rates below use actual starts as the denominator for podium, points-scoring and DNF rates. Actual starts are total entries less DNS and DNP entries.

| Circuit type | Entries | Actual starts | DNF count | Podium rate of starts | Points-scoring rate of starts | DNF rate of starts | Non-classified entries | Non-classified rate of entries |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RACE | 3,720 | 3,691 | 477 | 14.87% | 49.58% | 12.92% | 522 | 14.03% |
| STREET | 1,345 | 1,330 | 215 | 14.89% | 49.62% | 16.17% | 233 | 17.32% |
| ROAD | 142 | 141 | 22 | 14.89% | 49.65% | 15.60% | 23 | 16.20% |
| **Total** | **5,207** | **5,162** | **714** | — | — | **13.83%** | **778** | **14.95%** |

The three circuit types have very similar podium and points-scoring rates in this pooled sample. The higher observed DNF rate for STREET and ROAD categories is descriptive only; circuit type is entangled with venue, season, car regulations and race events.

### C. Net grid-to-finish movement by circuit type (BP5_Q3)

Valid classified starts with numeric grid and finish positions: **4,319** (RACE 3,121; STREET 1,080; ROAD 118). The analysis excludes non-classified entries and classified entries without a numeric grid position.

| Circuit type | Classified starts | Gained places | Lost places | No change | Average positions gained |
|---|---:|---:|---:|---:|---:|
| RACE | 3,121 | 1,669 (53.5%) | 922 (29.5%) | 530 (17.0%) | +0.985 |
| STREET | 1,080 | 593 (54.9%) | 295 (27.3%) | 192 (17.8%) | +1.158 |
| ROAD | 118 | 57 (48.3%) | 44 (37.3%) | 17 (14.4%) | +1.169 |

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
- Six charts generated from the committed JSON query outputs are stored in [`visualisations/charts/`](../../visualisations/charts/) and reproducible via [`scripts/phase4/phase4_bp5_charts.py`](../../scripts/phase4/phase4_bp5_charts.py) from [`outputs/circuit_characteristics/`](../../outputs/circuit_characteristics/).

## 6. Validation audit and remaining checks

**Completed and reconciled:**

- All nine collection counts match the Phase 2 baseline: 27,848 documents.
- All 256 race records have usable circuit type, course length and turn count.
- The `race_results.raceId` → `races.id` join has zero orphans.
- Driver-entry counts and distinct Grand Prix counts were kept separate.
- The BP5_Q2 actual-start denominator reconciles to 5,162 (5,207 entries less 43 DNS and 2 DNP).
- BP5_Q3 movement categories reconcile to 4,319 eligible classified starts.
- BP5_Q4A and Q4B bins are mutually exclusive and exhaustive; DNF rates use actual starts.
- Six locally generated charts were checked against the Phase 4 JSON source outputs.

**Not part of the completed analysis:**

- A 2015–2021 versus 2022–2026 sensitivity split was considered but is not claimed as completed.
- All Phase 4 scripts ([`phase4_bp5_run.py`](../../scripts/phase4/phase4_bp5_run.py), [`phase4_bp5_charts.py`](../../scripts/phase4/phase4_bp5_charts.py)), JSON exports ([`outputs/circuit_characteristics/`](../../outputs/circuit_characteristics/)), and six BP5 chart PNGs ([`visualisations/charts/`](../../visualisations/charts/)) are committed in this branch.


## 7. Visualisations generated

The Phase 4 work generated six charts from the executed JSON outputs and verified the chart values against their source results:

- BP5_Q1: [Races by Circuit Type](../../visualisations/charts/bp5_1_races_by_circuit_type.png)
- BP5_Q2: [Average Finish by Circuit Type](../../visualisations/charts/bp5_2_avg_finish_by_circuit_type.png) & [Podium and Non-Classified Rate by Circuit Type](../../visualisations/charts/bp5_3_podium_and_nc_rate_by_circuit_type.png)
- BP5_Q3: [Positions Gained by Circuit Type](../../visualisations/charts/bp5_4_positions_gained_by_circuit_type.png)
- BP5_Q4A: [Track Length vs. Positions Gained](../../visualisations/charts/bp5_5_track_length_vs_positions_gained.png)
- BP5_Q4B: [Turns vs. Positions Gained](../../visualisations/charts/bp5_6_turns_vs_positions_gained.png)

## 8. Managerial interpretation and recommendations

The pooled results show very similar podium and points-scoring rates across the three circuit types, so circuit type alone offers limited separation on those outcomes in this dataset. STREET has a higher observed DNF rate than RACE (16.17% vs. 12.92% of actual starts), while ROAD is 15.60% but represents only seven races at one venue. DNF rates vary only slightly across lap-length bands (13.78%–13.90%) and more across turn-count bands (13.05%–14.68%). Teams should use these profiles as prompts for venue-specific review, then examine season, car, reliability and race-event context before changing preparation priorities. Net position movement is not an overtaking count, and the available data cannot isolate the cause of these differences.

## 9. Limitations

- No direct overtaking counts, DRS usage, tyre data, weather, setup, incidents, safety-car exposure, penalties as a unified measure, or car-performance telemetry in these core collections.
- Circuit type, course length and turn count are descriptive features, not complete measures of track difficulty.
- Position movement is a proxy and is influenced by starting position, retirements, strategy and race events.
- Race regulations, car designs, points systems and calendar composition changed during 2015–2026.
- Repeated races at the same venue are not independent circuit designs; distinguish race-level observations from unique circuits.
- Avoid causal language and avoid ranking circuits as inherently easy or difficult from these fields alone.

## 10. Completion status

**Analytical execution:** Complete. Four read-only analytical questions were executed; BP5_Q4 was split into Q4A (lap-length bands) and Q4B (turn-count bands). Counts, joins, denominators, status categories, bands and chart source data were reconciled. DNF rates use actual starts (entries less DNS and DNP). No database collections or indexes were modified.

**Repository evidence packaging:** Complete. The Phase 4 execution script ([`phase4_bp5_run.py`](../../scripts/phase4/phase4_bp5_run.py)), chart script ([`phase4_bp5_charts.py`](../../scripts/phase4/phase4_bp5_charts.py)), JSON exports ([`outputs/circuit_characteristics/`](../../outputs/circuit_characteristics/)), audit reports ([`bp5_execution_report.md`](./bp5_execution_report.md), [`bp5_completion_report.md`](./bp5_completion_report.md)), and six BP5 chart PNGs ([`visualisations/charts/`](../../visualisations/charts/)) are committed in this branch.

**Next review:** Group review of PR #1 and Atlas Charts dashboard integration. The BP3 +19 recovery claim has been checked against the committed BP3_Q4 JSON export.
