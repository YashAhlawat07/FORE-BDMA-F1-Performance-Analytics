# BP5 Work Log and Handover

**Feature branch:** `feature/business-problem-5-circuit-analysis`  
**Scope:** Add the fifth group business problem without altering the existing database or claiming unexecuted results.

## Completed in this branch

- Added BP5: **Circuit Characteristics and Their Influence on Race Outcomes**.
- Documented the business question, rationale, data fields, units, analytical unit, four MongoDB Compass-ready read-only pipelines, denominators, validation checklist, chart plan, limitations and conditional managerial use.
- Added a query index under `queries/business-problem-5/README.md`.
- Updated the repository README to list BP5 and clearly disclose its execution status.
- Updated the final report draft to include BP5 while marking local execution and evidence as pending.
- Updated the presentation outline with a BP5 slide and caveats.

## Important boundary

The connected GitHub integration can edit repository files, but it cannot access the user's local MongoDB server at `127.0.0.1:27017` or execute the Compass pipelines against that local database. Therefore:

- BP5's four pipelines have **not** been executed.
- No BP5 JSON output, charts, findings or evidence screenshots have been fabricated.
- No MongoDB collection, index or local file has been changed.
- Existing BP1–BP4 analysis and outputs have not been rewritten.
- Individual dashboards remain deferred.

## Required local completion steps

1. Open MongoDB Compass and connect to `127.0.0.1:27017`.
2. Open `f1_analytics_2015_2026`; run BP5_Q1 through BP5_Q4 from the BP5 analysis document.
3. Verify distinct circuit types, null coverage, join completeness, denominator counts and sample sizes. Inspect the provisional BP5_Q4 bands before interpretation.
4. Export each real result to `outputs/business-problem-5/` and retain the exact pipeline used.
5. Generate 2–4 charts from the exported results, showing sample sizes and units.
6. Add actual findings and conditional recommendations to the BP5 analysis and consolidated insights.
7. Update final report and presentation with evidence-backed results, then merge this PR after group review.

## Review checklist

- [ ] All four Compass pipelines executed successfully.
- [ ] Join counts and race-level versus driver-entry denominators reconciled.
- [ ] Circuit-type values and course-length/turn distributions inspected.
- [ ] Provisional bins reviewed for balanced sample sizes.
- [ ] JSON exports saved and reproducible.
- [ ] Charts generated from actual outputs.
- [ ] Findings and recommendations reviewed for non-causal wording.
- [ ] Group reviewed and approved the changes.
