# Business Problem 3: Qualifying-to-Race Conversion and Race Execution

**Central Question:** How effectively do drivers and constructors convert starting-grid positions into final classified race finishes (`2015–2026`)?  
**Collections Used:** `race_results`, `qualifying_results` (joined via two-field `$lookup` on `raceId` + `driverId`), `races`, `drivers`, `constructors`.  

## Managerial problem and decision supported

**Managerial challenge:** Strong qualifying positions do not automatically translate into expected race results. Teams need to understand how effectively starting positions are converted into finishes and where race execution appears to gain or lose ground.

**Decision supported:** Compare race outcomes with actual starting-grid positions, assess win/podium conversion and net grid-to-finish movement, and identify patterns for further review. Net position movement is not a direct overtaking count and does not isolate the cause of a result.

**MongoDB Queries:** `BP3_Q1`, `BP3_Q2`, `BP3_Q3`, `BP3_Q4`.

---

## 1. Metric Definitions & Methodology
- **Two-Field Compound Join:** `race_results` joined to `qualifying_results` using `$lookup` with `let: { rId: "$raceId", dId: "$driverId" }` and `$expr` matching both fields.
- **Positions Gained:** `gridPositionNumber - positionNumber` (calculated only when both `gridPositionNumber != null` and `positionNumber != null`). Positive = gained places; negative = lost places.
- **Grid vs. Qualifying:** Uses `gridPositionNumber` (actual starting slot after penalties) rather than `qualificationPositionNumber`.

---

## 2. Key Findings (Verified MongoDB Outputs)

### A. Grid Position vs. Finishing Outcome (`BP3_Q3`)
| Starting Grid Slot | Starts | Classified | Win Rate | Podium Rate | Avg Classified Finish |
|---:|---:|---:|---:|---:|---:|
| **P1 (Pole)** | 255 | 236 | **55.3%** | **82.0%** | **1.97** |
| **P2** | 256 | 243 | 23.4% | 71.5% | 3.26 |
| **P3** | 256 | 234 | 9.8% | 53.5% | 4.06 |
| **P4** | 256 | 231 | 3.9% | 36.3% | 4.48 |
| **P5** | 256 | 223 | 1.6% | 17.6% | 5.89 |
| **P6** | 256 | 228 | 2.0% | 12.5% | 6.45 |

### B. Driver & Constructor Conversion (`BP3_Q1` & `BP3_Q2`, min 50 classified starts)
- **Highest Avg Positions Gained (Drivers):** **Marcus Ericsson** (`+2.97`, avg grid `16.21` → avg finish `13.24`), **Lance Stroll** (`+2.33`, `14.05` → `11.72`), **Daniil Kvyat** (`+1.84`), **Nicholas Latifi** (`+1.82`), **Esteban Ocon** (`+1.78`).
- **Lowest / Negative Avg Positions Gained:** Front-running qualifiers such as **Valtteri Bottas** (`-0.03`, avg grid `8.03` → finish `8.06`), **Lando Norris** (`+0.02`, `6.24` → `6.21`), and **Oscar Piastri** (`+0.16`, `5.92` → `5.75`)—reflecting a **ceiling effect** when starting near the front.
- **Largest Recorded Net Position Gains (`BP3_Q4`):**
  1. **Max Verstappen** (`+19`, P21 → P2, 2026 São Paulo GP). The starting and finishing positions are corroborated by the [official Formula 1 race result](https://www.formula1.com/en/results/2026/races/1299/brazil/race-result) and [FIA race report](https://www.fia.com/news/f1-norris-triumphs-sao-paulo-mercedes-secure-2026-constructors-championship). The BP3_Q4 JSON export is not currently present in this repository branch, so the query-level evidence is not independently reproducible from GitHub.
  2. **Sebastian Vettel** (`+18`, P20 → P2, 2019 German GP)
  3. **Kimi Antonelli** (`+18`, P19 → P1, 2026 Italian GP)
  4. **Max Verstappen** (`+18`, P20 → P2, 2021 Russian GP)
  5. **Lewis Hamilton** (`+18`, P21 → P3, 2016 Belgian GP)
- **Chart:** ![Grid vs Finish and Conversion](file:///c:/Users/yasha/DBMS-Individual-Assignment-1/project/documentation/phase-3/charts/bp3_grid_vs_finish_and_conversion.png)

---

## 3. Interpretation, Recommendation & Limitations
- **Finding → Interpretation:** Starting **P1** yields a **55.3%** win rate and **82.0%** podium rate, whereas P4 drops to **3.9%** win rate. Meanwhile, midfield/back-of-grid drivers show higher `avgPositionsGained` largely because attrition ahead creates natural upward movement (ceiling/floor effect), not necessarily superior racecraft.
- **Recommendation:** Evaluate drivers against **expected finish for their grid slot** (`BP3_Q3`) rather than raw `positionsGained` alone, and prioritise Saturday qualifying performance since P1 and P2 starters won **201 of 256 races (78.5%)**. This share is calculated from the implied win counts (141 from P1 and 60 from P2), not by adding the two slot-specific win rates.
- **Limitations:** Non-finishers (`DNF`: 714, `DNS`: 43, `DSQ`: 17, `NC`: 2) are excluded from `positionsGained`; qualifying position does not *cause* race outcome independently of strategy, weather, and reliability.
