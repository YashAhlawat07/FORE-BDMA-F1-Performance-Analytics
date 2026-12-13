# Business Problem 4: Pit-Stop Operational Efficiency and Consistency

**Central Question:** How do recorded pit-lane times vary across constructors, drivers, and seasons (`2015–2026`), and how do unusually long stops affect summary metrics?  
**Collections Used:** `pit_stops` (9,117 docs), `constructors` (23 docs), `drivers` (59 docs).  

## Managerial problem and decision supported

**Managerial challenge:** Pit-lane operations are time-sensitive, but unusually long recorded stops can distort averages and make team comparisons misleading. Teams need to distinguish typical operational performance from exceptional events.

**Decision supported:** Compare typical pit-lane elapsed time and variability using robust summaries, then investigate unusually long stops separately. The available field measures total pit-lane elapsed time, not stationary tyre-change time.

**MongoDB Queries:** `BP4_Q1`, `BP4_Q2`, `BP4_Q3`, `BP4_Q4`.

---

## 1. Mandatory Analytical Rules Applied
- All **9,117** pit-stop documents are preserved in MongoDB (no deletions).
- `timeMillis` measures **total pit-lane elapsed time** (entry to exit), **not** stationary tyre-change time.
- **Primary Analysis:** `timeMillis <= 60000` (8,603 stops, `94.36%`), using **median** (`$median`) as the primary metric.
- **Sensitivity Analysis:** All **9,117** stops including `514` stops `> 60,000 ms` (`5.64%`), comparing median vs. mean.

---

## 2. Key Findings (Verified MongoDB Outputs)

### A. Constructor Primary (`<= 60s`) vs. All-Stops Sensitivity (`BP4_Q1` & `BP4_Q2`)
| Constructor | Stops (`<=60s`) | Primary Median | Primary Mean | Primary StdDev | Total Stops | `>60s` Stops (%) | All-Stops Median | All-Stops Mean (Skewed) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **RB** | 72 | **22.737s** | 24.734s | 4.669s | 78 | 6 (7.69%) | 23.415s | 141.460s |
| **Mercedes** | 864 | **23.180s** | 24.032s | 4.120s | 918 | 54 (5.88%) | 23.415s | 104.808s |
| **Red Bull** | 873 | **23.279s** | 24.142s | 4.189s | 921 | 48 (5.21%) | 23.477s | 100.773s |
| **Ferrari** | 831 | **23.342s** | 24.259s | 4.360s | 876 | 45 (5.14%) | 23.575s | 99.056s |
| **Kick Sauber** | 151 | 23.419s | 24.611s | 5.033s | 160 | 9 (5.62%) | 23.715s | 91.102s |
| **McLaren** | 841 | 23.567s | 24.590s | 5.000s | 897 | 56 (6.24%) | 23.810s | 110.559s |
| **Racing Bulls** | 132 | 23.580s | **23.848s** | **3.847s** | 134 | 2 (1.49%) | 23.662s | 50.975s |

- **Why Median Matters:** Including the 514 stops `> 60s` (primarily red-flag wait times, up to `3,069.017s` at the 2022 British GP Lap 1 red flag) inflates means sharply. For the high-volume comparisons, mean pit-lane time rises by about `4.1x–4.5x` (Mercedes `24.032s` → `104.808s`; Red Bull `24.142s` → `100.773s`; Ferrari `24.259s` → `99.056s`; McLaren `24.590s` → `110.559s`). Some lower-volume constructor IDs show even larger inflation. For Mercedes, Red Bull, Ferrari and McLaren, medians shift by less than `0.3s`; the `RB` row is an exception, shifting by `0.678s` with only 72 primary stops.

**Constructor-ID note:** `RB` (`constructorId: rb`) is a separate F1DB constructor record from **Red Bull** (`constructorId: red-bull`) and **Racing Bulls** (`constructorId: racing-bulls`). Do not combine these rows without an explicitly defined historical team-mapping method. The `RB` row's 72 primary stops are also a much smaller sample than the three leading high-volume teams.

### B. Season-Wise Trends (`BP4_Q3`)
- Primary `<= 60s` median pit-lane time remained remarkably stable between **23.3s and 24.2s** across 2015–2026 (`24.244s` in 2015 → `23.520s` in 2019 → `23.688s` in 2022).
- The share of `> 60s` stops spiked in **2021** (`13.78%`, 110 stops) and **2020** (`10.44%`, 62 stops) due to multiple red-flag races, compared to **0%** in **2025** (0 stops `> 60s`) and **0.19%** in **2018** (1 stop).

### C. Intra-Team Driver Comparison (`BP4_Q4`)
- Within Ferrari (`<= 60s`, min 50 stops), median pit-lane times are tightly clustered (`23.089s` Sainz, `23.342s` Hamilton, `23.346s` Leclerc, `23.474s` Vettel), confirming pit-lane execution is primarily a team-level process.
- **Charts:**
  - ![Constructor Pit Median vs Mean](file:///c:/Users/yasha/DBMS-Individual-Assignment-1/project/documentation/phase-3/charts/bp4_constructor_pit_median_vs_mean.png)
  - ![Season Pit Trends](file:///c:/Users/yasha/DBMS-Individual-Assignment-1/project/documentation/phase-3/charts/bp4_pit_season_trends.png)

---

## 3. Interpretation, Recommendation & Limitations
- **Finding → Interpretation:** Mercedes (`23.180s`, `stdDev = 4.120s`), Red Bull (`23.279s`, `stdDev = 4.189s`), and Ferrari (`23.342s`, `stdDev = 4.360s`) show the tightest large-sample pit-lane execution (`> 800` stops each).
- **Recommendation:** Operations teams should monitor **median pit-lane time** and **standard deviation** on `timeMillis <= 60000` while flagging `> 60,000 ms` stops separately for context review (red flag vs. mechanical/wheel-gun delay).
- **Limitations:** `pit_stops` does not separate stationary tyre-change time from pit-lane driving time, does not include tyre compound or track pit-lane speed limits, and shortest stop duration alone does not prove strategic superiority.
