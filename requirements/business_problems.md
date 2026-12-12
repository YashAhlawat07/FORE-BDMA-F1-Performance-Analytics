# Approved Business Problems

**Central Business Problem:** How can Formula 1 teams use historical race, driver, constructor, qualifying and pit-stop data (`2015–2026`) to evaluate performance, identify operational weaknesses and improve future race preparation?

1. **BP1 — Driver Performance and Consistency Management:** Total GP points, wins, podiums, top-10 frequency, DNF rates, `pointsPerStart`, average/std-dev classified finish, and season trends (`race_results`, `drivers`).
2. **BP2 — Constructor Competitiveness and Team Performance:** Total GP points, wins, podiums, `pointsPerRace`, points-scoring entry %, era comparisons (`2015–2021` vs. `2022–2026`), and driver contributions (`race_results`, `constructors`, `drivers`).
3. **BP3 — Qualifying-to-Race Conversion and Race Execution:** Two-field `$lookup` (`raceId` + `driverId`) between `race_results` and `qualifying_results`; `positionsGained = gridPositionNumber - positionNumber`; grid-slot win/podium rates.
4. **BP4 — Pit-Stop Operational Efficiency and Consistency:** Primary comparison on `timeMillis <= 60000` using **median** pit-lane elapsed time + all-record sensitivity comparison (`9,117` stops retained).
