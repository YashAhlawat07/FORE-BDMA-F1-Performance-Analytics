# Final Presentation Outline & Speaker Notes (12-Minute Deck)

1. **Slide 1 — Title & Team:** Formula 1 Performance Analytics: Driver, Constructor, Circuit and Race Strategy Analysis (`2015–2026`), FORE School of Management PGDM-BDA, 5 group members & roll numbers.
2. **Slide 2 — Why F1 & F1DB (`2015–2026`):** Structured multi-entity domain; F1DB `v2026.23.0` (CC BY 4.0); starts in 2015 (Max Verstappen's debut, 256 Grands Prix).
3. **Slide 3 — Data Quality & Null Preservation:** 47 raw CSVs → 9 core collections (`27,848` docs); 0 duplicates, 0 orphans; structural nulls preserved; pit-lane elapsed time vs. stationary time explained.
4. **Slide 4 — MongoDB Architecture & Indexing:** 9 referenced collections (`f1_analytics_2015_2026`), 10 unique + 7 supporting indexes, single-field & two-field `$lookup` (`raceId` + `driverId`).
5. **Slide 5 — BP1 (Driver Performance):** Chart `bp1_driver_points_and_efficiency.png` — Hamilton (`3,725.5` pts, `92.2%` top-10, `4.7%` DNF) vs. Verstappen (`76` wins, `141` podiums, `3.62` avg finish).
6. **Slide 6 — BP2 (Constructor Competitiveness):** Chart `bp2_constructor_points_and_trends.png` — Mercedes (`7,104.5` pts, `88.5%` scoring entries), Red Bull (`5,682.5` pts), Ferrari (`5,197.5` pts, `81.4%` scoring entries).
7. **Slide 7 — BP3 (Qualifying-to-Race Conversion):** Chart `bp3_grid_vs_finish_and_conversion.png` — P1 `55.3%` win / `82.0%` podium rate; grid ceiling/floor effects in `positionsGained`.
8. **Slide 8 — BP4 (Pit-Stop Efficiency):** Charts `bp4_constructor_pit_median_vs_mean.png` & `bp4_pit_season_trends.png` — `<= 60s` medians (`23.18s–23.58s`) vs. roughly 4.1x–4.5x mean inflation for high-volume teams.
9. **Slide 9 — BP5 (Circuit Characteristics):** Circuit-type and track-profile comparisons — podium/points-scoring rates are similar across circuit types, while observed DNF rates vary; emphasise small ROAD sample and non-causal interpretation. Reference the committed BP5 charts (`bp5_1`–`bp5_6`) in `visualisations/charts/` and JSON outputs in `outputs/circuit_characteristics/`.
10. **Slide 10 — Recommendations & Limitations:** Actionable team KPIs (DNF rate, dual-car scoring %, grid-adjusted conversion, median pit-lane time, circuit-profile review) + caveats (no financial/causal claims).
11. **Slide 11 — Conclusion & Q&A:** Reproducible MongoDB analytics workflow and dashboard walkthrough.
