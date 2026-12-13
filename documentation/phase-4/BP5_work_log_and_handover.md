# BP5 Work Log and Handover

**Feature branch:** `feature/business-problem-5-circuit-analysis`  
**Status:** Analytical execution complete; repository evidence packaging incomplete.

## Completed analysis

- BP5 covers circuit type, lap length and turn count against race outcomes, reliability and net grid-to-finish movement.
- Four read-only analytical questions were executed locally; BP5_Q4 was split into Q4A (lap-length bands) and Q4B (turn-count bands), producing five output groups.
- The analysis used the 2015–2026 local database `f1_analytics_2015_2026`; the subsequent Atlas transfer report verified all 27,848 documents, indexes, BSON types, relationships and full content.
- All nine collection counts reconciled to 27,848; the race-results-to-races join had zero orphans; all 256 race records had circuit type, course length and turn count.
- BP5_Q2 starts = entries less DNS and DNP. Podium, points-scoring and DNF rates use actual starts; non-classified rate uses entries.
- BP5_Q4A/B DNF rates were corrected to use actual starts. Their bins are final and mutually exclusive.
- Grid-to-finish movement is calculated only for classified finishes with numeric grid positions. It is net movement, not overtaking count.
- The BP5 audit reconciled the result tables and checked generated charts against their JSON source data.
- No MongoDB collection or index was modified by the BP5 analysis.

## Verified headline results

- Circuit calendar: RACE 183 Grands Prix / 23 circuits; STREET 66 / 9; ROAD 7 / 1.
- Podium rates of actual starts were approximately 14.9% across all three circuit types; points-scoring rates were approximately 49.6%.
- DNF rate of actual starts: RACE 12.92%, STREET 16.17%, ROAD 15.60%.
- Average net positions gained among eligible classified starts: RACE +0.985, STREET +1.158, ROAD +0.483.
- Lap-length DNF rates were 13.78%, 13.79%, and 13.90% (short, medium, long).
- Turn-band DNF rates were 13.05%, 13.71%, and 14.68% (low, medium, high).
- These are descriptive pooled comparisons; they do not establish that circuit characteristics cause outcomes. ROAD has only seven races at one venue.

## Repository packaging gap — do not overlook

The following Phase 4 artifacts were generated locally but are **not present in this Git branch** at the time of this audit:

1. Phase 4 execution script (local project script: `phase4_bp5_run.py`).
2. Five JSON output groups: BP5_Q1, BP5_Q2, BP5_Q3, BP5_Q4A, BP5_Q4B.
3. BP5 audit summary / reconciliations.
4. Six BP5 chart PNGs.

The current BP5 report documents the findings and query logic, but GitHub reviewers cannot independently reproduce the numbers or inspect the charts until these source artifacts are committed. Do not mark the repository PR as fully complete or submission-ready before that packaging is done.

## Important interpretation safeguards

- `positionsGained = gridPositionNumber - positionNumber`; it is not an overtaking count.
- Non-classified results include multiple statuses; DNF is not interchangeable with DNS, DNP, DSQ or NC.
- DNF rate denominator is actual starts (entries less DNS and DNP); do not divide by all entries.
- Circuit type is entangled with specific venues, seasons, regulations, car performance and race events.
- ROAD sample is only seven races at one circuit.
- The analysis does not measure setup, weather, tyre degradation, overtaking attempts, DRS usage or telemetry.

## Next actions

1. Add the original Phase 4 execution script, five JSON exports, audit summary and six chart PNGs from the local project to this branch.
2. Verify that the committed artifacts match the report values and chart source files.
3. Update the final report and presentation with the completed BP5 findings and charts.
4. Keep the PR unmerged until the group has reviewed the evidence and dashboard work.
