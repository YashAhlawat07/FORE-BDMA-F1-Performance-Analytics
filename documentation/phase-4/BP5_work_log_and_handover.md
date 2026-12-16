# BP5 Work Log and Handover

**Original implementation branch:** `feature/business-problem-5-circuit-analysis`  
**Current authoritative branch:** `main`  
**Status:** BP5 analysis, evidence packaging and merge to `main` are complete.

## Completed analysis

- BP5 covers circuit type, lap length and turn count against race outcomes, reliability and net grid-to-finish movement.
- Four read-only analytical questions were executed locally; BP5_Q4 was split into Q4A (lap-length bands) and Q4B (turn-count bands), producing five output groups.
- The analysis used the 2015–2026 local database `f1_analytics_2015_2026`; the subsequent Atlas transfer report verified all 27,848 documents, indexes, BSON types, relationships and full content.
- All nine collection counts reconciled to 27,848; the race-results-to-races join had zero orphans; all 256 race records had circuit type, course length and turn count.
- BP5_Q2 starts = entries less DNS and DNP. Podium, points-scoring and DNF rates use actual starts; non-classified rate uses entries.
- BP5_Q4A/B DNF rates use actual starts. Their bins are mutually exclusive.
- Grid-to-finish movement is calculated only for classified finishes with numeric grid positions. It is net movement, not overtaking count.
- The BP5 audit reconciled the result tables and checked generated charts against their JSON source data.
- No MongoDB collection or index was modified by the BP5 analysis.

## Verified headline results

- Circuit calendar: RACE 183 Grands Prix / 23 circuits; STREET 66 / 9; ROAD 7 / 1.
- Podium rates of actual starts were approximately 14.9% across all three circuit types; points-scoring rates were approximately 49.6%.
- DNF rate of actual starts: RACE 12.92%, STREET 16.17%, ROAD 15.60%.
- Average net positions gained among eligible classified starts: RACE +0.985, STREET +1.158, ROAD +1.169.
- Lap-length DNF rates were 13.78%, 13.79%, and 13.90% (short, medium, long).
- Turn-band DNF rates were 13.05%, 13.71%, and 14.68% (low, medium, high).
- These are descriptive pooled comparisons; they do not establish that circuit characteristics cause outcomes. ROAD has only seven races at one venue.

## Repository evidence packaged on main

1. Execution and chart scripts: [`scripts/phase4/phase4_bp5_run.py`](../../scripts/phase4/phase4_bp5_run.py), [`scripts/phase4/phase4_bp5_charts.py`](../../scripts/phase4/phase4_bp5_charts.py).
2. JSON outputs: [`outputs/circuit_characteristics/`](../../outputs/circuit_characteristics/).
3. Reports and query library: [`bp5_execution_report.md`](./bp5_execution_report.md), [`bp5_completion_report.md`](./bp5_completion_report.md), [`bp5_query_library.md`](./bp5_query_library.md), [`business_problem_5_circuit_analysis.md`](./business_problem_5_circuit_analysis.md).
4. Six BP5 chart PNGs in [`visualisations/charts/`](../../visualisations/charts/).

The BP5 implementation pull request [#1](https://github.com/YashAhlawat07/FORE-BDMA-F1-Performance-Analytics/pull/1) is merged. The `main` branch is the source of truth.

## Important interpretation safeguards

- `positionsGained = gridPositionNumber - positionNumber`; it is not an overtaking count.
- Non-classified results include multiple statuses; DNF is not interchangeable with DNS, DNP, DSQ or NC.
- DNF rate denominator is actual starts (entries less DNS and DNP); do not divide by all entries.
- Circuit type is entangled with specific venues, seasons, regulations, car performance and race events.
- ROAD sample is only seven races at one circuit.
- The analysis does not measure setup, weather, tyre degradation, overtaking attempts, DRS usage or telemetry.

## Remaining presentation check

The Atlas Charts dashboard URL is recorded in the root README and final submission checklist. Before LMS submission, open it in a signed-out browser and confirm the published dashboard contents. The committed presentation, chart PNGs and JSON outputs are the fallback for a live-demo failure.
