# Deliverable 2: Dataset Filtering Report (2015–2026)

**Analytical Period:** `2015 <= year <= 2026` (inclusive; starting with Max Verstappen's 2015 F1 debut through the 2026 season in F1DB `v2026.23.0`).  
**Source Directory (Read-Only):** `project/data/raw/f1db-csv/`  
**Filtered Output Directory:** `project/data/processed/2015-2026/`  
**Reproducibility Script:** `project/scripts/phase1_filter_and_audit.py`

---

## 1. Filtering Rules Applied

1. **Race-Related Analytical Files (6 files):**
   - Retained all rows where `2015 <= int(year) <= 2026`.
   - No field values were modified, no missing values were imputed, and no duplicates or outliers were removed.

2. **Reference Collections (3 files):**
   - **Drivers (`f1db-drivers.csv`):** Retained drivers whose `id` appears in the **union** of `driverId` values across filtered `race_results`, `qualifying_results`, `pit_stops`, and `driver_standings`.
   - **Constructors (`f1db-constructors.csv`):** Retained constructors whose `id` appears in the **union** of `constructorId` values across filtered `race_results`, `qualifying_results`, `pit_stops`, and `constructor_standings`.
   - **Circuits (`f1db-circuits.csv`):** Retained circuits whose `id` appears in `circuitId` of filtered `races`.

---

## 2. Filtering Summary Table

| Collection | Source & Output Filename | Original Rows | Filtered Rows | Excluded Rows | Filtering Condition | Min Year | Max Year | Columns |
|---|---|---:|---:|---:|---|---:|---:|---:|
| `races` | `f1db-races.csv` | 1,172 | **256** | 916 | `2015 <= year <= 2026` | 2015 | 2026 | 47 |
| `race_results` | `f1db-races-race-results.csv` | 27,797 | **5,207** | 22,590 | `2015 <= year <= 2026` | 2015 | 2026 | 34 |
| `qualifying_results` | `f1db-races-qualifying-results.csv` | 27,214 | **5,190** | 22,024 | `2015 <= year <= 2026` | 2015 | 2026 | 24 |
| `pit_stops` | `f1db-races-pit-stops.csv` | 22,867 | **9,117** | 13,750 | `2015 <= year <= 2026` | 2015 | 2026 | 15 |
| `driver_standings` | `f1db-races-driver-standings.csv` | 21,735 | **5,364** | 16,371 | `2015 <= year <= 2026` | 2015 | 2026 | 10 |
| `constructor_standings` | `f1db-races-constructor-standings.csv` | 10,742 | **2,599** | 8,143 | `2015 <= year <= 2026` | 2015 | 2026 | 11 |
| `drivers` | `f1db-drivers.csv` | 921 | **59** | 862 | `id` in union of referenced `driverId`s | N/A | N/A | 32 |
| `constructors` | `f1db-constructors.csv` | 187 | **23** | 164 | `id` in union of referenced `constructorId`s | N/A | N/A | 22 |
| `circuits` | `f1db-circuits.csv` | 78 | **33** | 45 | `id` in referenced `circuitId`s (`races`) | N/A | N/A | 13 |

---

## 3. Comparison Against Reference Audit Counts

All 9 filtered row counts **match the earlier reference audit counts 100% identically** (`races`: 256, `race_results`: 5,207, `qualifying_results`: 5,190, `pit_stops`: 9,117, `driver_standings`: 5,364, `constructor_standings`: 2,599, `drivers`: 59, `constructors`: 23, `circuits`: 33).

---

## 4. Year-by-Year Race Coverage (2015–2026)

| Season | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | **Total** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Races** | 19 | 21 | 20 | 21 | 21 | 17 | 22 | 22 | 22 | 24 | 24 | 23 | **256** |

*Note:* 2020 had 17 races due to COVID-19 calendar cancellations; 2024–2025 expanded to 24 races; 2026 has 23 races in `v2026.23.0`.
