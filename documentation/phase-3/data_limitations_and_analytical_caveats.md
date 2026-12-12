# Data Limitations and Analytical Caveats (2015–2026)

1. **Historical Calendar & Scoring Changes:**
   - Season lengths varied from **17** races (2020) to **24** races (2024–2025) and **23** in 2026. Raw season totals are not directly comparable without per-race/per-start normalisation.
   - The **+1 fastest-lap bonus point** existed only from **2019 to 2024** (abolished in 2025).
   - The **2021 Belgian Grand Prix** (`raceId: 1047`) awarded **half points** due to rain stoppage.
   - **Sprint races** (introduced in 2021) award points included in `driver_standings` and `constructor_standings` but excluded from Grand Prix `race_results.points`.

2. **All-Time Reference Totals:**
   - `drivers.total*` and `constructors.total*` include pre-2015 history and were strictly excluded from `2015–2026` metrics.

3. **Constructor Rebrandings & Driver Substitutions:**
   - Organisational continuities such as *Force India → Racing Point → Aston Martin*, *Toro Rosso → AlphaTauri → RB → Racing Bulls*, and *Sauber → Alfa Romeo → Kick Sauber* appear under distinct `constructorId`s.

4. **Missing Values & Status Codes:**
   - `race_results.points = null` (2,647 rows) represents 0 points scored and is handled via `$ifNull: ["$points", 0]` only inside sum aggregations.
   - `race_results.positionNumber = null` (778 rows: `714 DNF`, `43 DNS`, `17 DSQ`, `2 DNP`, `2 NC`) is excluded from `avgFinishPos` and `positionsGained`—never treated as `0`.

5. **Pit-Stop Timing Scope:**
   - `pit_stops.timeMillis` measures **pit-lane elapsed time** (entry to exit), not stationary tyre-change time, and varies by circuit pit-lane length. Red-flag stops (`> 60,000 ms`) are retained and separated analytically rather than deleted.

6. **Causal & Financial Boundaries:**
   - Correlation does not prove causation. Team budgets, cost-cap compliance, profitability, salaries, and sponsorship ROI cannot be inferred from F1DB.
