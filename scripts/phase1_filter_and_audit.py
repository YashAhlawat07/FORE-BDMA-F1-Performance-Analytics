"""
Phase 1 Reproducible Filtering & Data Quality Audit Script
----------------------------------------------------------
Read-only on project/data/raw/f1db-csv/.
Outputs:
  1. Filtered 2015-2026 CSVs in project/data/processed/2015-2026/
  2. Verified audit metrics JSON in project/documentation/phase-1/evidence/audit_metrics.json

Note: This script is a Phase 1 data-preparation and validation utility,
kept separate from MongoDB coursework deliverables.
"""

import csv
import json
import os
import statistics
from collections import Counter, defaultdict

ROOT = r"c:\Users\yasha\DBMS-Individual-Assignment-1\project"
RAW_DIR = os.path.join(ROOT, "data", "raw", "f1db-csv")
PROC_DIR = os.path.join(ROOT, "data", "processed", "2015-2026")
EVIDENCE_DIR = os.path.join(ROOT, "documentation", "phase-1", "evidence")

os.makedirs(PROC_DIR, exist_ok=True)
os.makedirs(EVIDENCE_DIR, exist_ok=True)

MIN_YEAR = 2015
MAX_YEAR = 2026

RACE_FILES = {
    "races": "f1db-races.csv",
    "race_results": "f1db-races-race-results.csv",
    "qualifying_results": "f1db-races-qualifying-results.csv",
    "pit_stops": "f1db-races-pit-stops.csv",
    "driver_standings": "f1db-races-driver-standings.csv",
    "constructor_standings": "f1db-races-constructor-standings.csv",
}

REF_FILES = {
    "drivers": "f1db-drivers.csv",
    "constructors": "f1db-constructors.csv",
    "circuits": "f1db-circuits.csv",
}


def read_csv(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames), list(reader)


def write_csv(path, fieldnames, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def infer_type(values):
    non_empty = [v for v in values if v != "" and v is not None]
    if not non_empty:
        return "all-null"
    is_bool = all(v in ("true", "false") for v in non_empty)
    if is_bool:
        return "boolean"
    is_int = True
    for v in non_empty:
        try:
            int(v)
        except ValueError:
            is_int = False
            break
    if is_int:
        return "integer"
    is_float = True
    for v in non_empty:
        try:
            float(v)
        except ValueError:
            is_float = False
            break
    if is_float:
        return "float"
    return "string"


def main():
    filtering_report = {}
    filtered_data = {}
    headers_map = {}

    # 1. Filter race-related files by 2015 <= year <= 2026
    for coll, fname in RACE_FILES.items():
        raw_path = os.path.join(RAW_DIR, fname)
        headers, rows = read_csv(raw_path)
        headers_map[coll] = headers
        kept = [r for r in rows if MIN_YEAR <= int(r["year"]) <= MAX_YEAR]
        filtered_data[coll] = kept
        write_csv(os.path.join(PROC_DIR, fname), headers, kept)

        years = [int(r["year"]) for r in kept]
        filtering_report[coll] = {
            "source_file": fname,
            "output_file": fname,
            "original_rows": len(rows),
            "filtered_rows": len(kept),
            "excluded_rows": len(rows) - len(kept),
            "condition": "2015 <= year <= 2026",
            "min_year": min(years) if years else None,
            "max_year": max(years) if years else None,
            "columns": len(headers),
        }

    # 2. Compute union of referenced IDs for reference collections
    driver_ids = set()
    for coll in ("race_results", "qualifying_results", "pit_stops", "driver_standings"):
        driver_ids.update(r["driverId"] for r in filtered_data[coll] if r["driverId"])

    constructor_ids = set()
    for coll in ("race_results", "qualifying_results", "pit_stops", "constructor_standings"):
        constructor_ids.update(r["constructorId"] for r in filtered_data[coll] if r["constructorId"])

    circuit_ids = set(r["circuitId"] for r in filtered_data["races"] if r["circuitId"])

    ref_sets = {
        "drivers": (driver_ids, "id in union(driverId from race_results, qualifying_results, pit_stops, driver_standings)"),
        "constructors": (constructor_ids, "id in union(constructorId from race_results, qualifying_results, pit_stops, constructor_standings)"),
        "circuits": (circuit_ids, "id in circuits referenced by filtered races (circuitId)"),
    }

    for coll, fname in REF_FILES.items():
        raw_path = os.path.join(RAW_DIR, fname)
        headers, rows = read_csv(raw_path)
        headers_map[coll] = headers
        id_set, cond = ref_sets[coll]
        kept = [r for r in rows if r["id"] in id_set]
        filtered_data[coll] = kept
        write_csv(os.path.join(PROC_DIR, fname), headers, kept)
        filtering_report[coll] = {
            "source_file": fname,
            "output_file": fname,
            "original_rows": len(rows),
            "filtered_rows": len(kept),
            "excluded_rows": len(rows) - len(kept),
            "condition": cond,
            "min_year": None,
            "max_year": None,
            "columns": len(headers),
            "referenced_unique_ids": len(id_set),
        }

    # 3. Missing values & column profiling
    missing_audit = {}
    for coll, rows in filtered_data.items():
        n = len(rows)
        cols = {}
        for h in headers_map[coll]:
            vals = [r[h] for r in rows]
            null_cnt = sum(1 for v in vals if v == "" or v is None)
            non_null = [v for v in vals if v != "" and v is not None]
            cols[h] = {
                "null_count": null_cnt,
                "null_pct": round((null_cnt / n * 100.0) if n else 0.0, 2),
                "observed_type": infer_type(vals),
                "example": non_null[0] if non_null else None,
                "unique_non_null": len(set(non_null)),
            }
        missing_audit[coll] = {"row_count": n, "columns": cols}

    # 4. Duplicate & Candidate Key checks
    def check_key(rows, key_fields):
        seen = Counter()
        null_keys = 0
        for r in rows:
            if any(r[k] == "" or r[k] is None for k in key_fields):
                null_keys += 1
            seen[tuple(r[k] for k in key_fields)] += 1
        dups = {str(k): v for k, v in seen.items() if v > 1}
        return {
            "key_fields": key_fields,
            "total_rows": len(rows),
            "unique_combinations": len(seen),
            "duplicate_combinations_count": len(dups),
            "extra_duplicate_rows": sum(v - 1 for v in dups.values()),
            "null_key_rows": null_keys,
            "is_unique": len(dups) == 0 and null_keys == 0,
            "sample_duplicates": dict(list(dups.items())[:10]),
        }

    key_audit = {}
    for coll, rows in filtered_data.items():
        # exact row duplicates
        row_tuples = [tuple(r[h] for h in headers_map[coll]) for r in rows]
        exact_dups = len(row_tuples) - len(set(row_tuples))
        key_audit[coll] = {"exact_row_duplicates": exact_dups, "candidate_keys": []}

    key_audit["drivers"]["candidate_keys"].append(check_key(filtered_data["drivers"], ["id"]))
    key_audit["constructors"]["candidate_keys"].append(check_key(filtered_data["constructors"], ["id"]))
    key_audit["circuits"]["candidate_keys"].append(check_key(filtered_data["circuits"], ["id"]))
    key_audit["races"]["candidate_keys"].append(check_key(filtered_data["races"], ["id"]))
    key_audit["races"]["candidate_keys"].append(check_key(filtered_data["races"], ["year", "round"]))

    key_audit["race_results"]["candidate_keys"].append(check_key(filtered_data["race_results"], ["raceId", "driverId"]))
    key_audit["race_results"]["candidate_keys"].append(check_key(filtered_data["race_results"], ["raceId", "driverId", "constructorId"]))
    key_audit["race_results"]["candidate_keys"].append(check_key(filtered_data["race_results"], ["raceId", "positionDisplayOrder"]))
    shared_car_rows = sum(1 for r in filtered_data["race_results"] if r["sharedCar"] == "true")
    key_audit["race_results"]["shared_car_true_count"] = shared_car_rows

    key_audit["qualifying_results"]["candidate_keys"].append(check_key(filtered_data["qualifying_results"], ["raceId", "driverId"]))
    key_audit["qualifying_results"]["candidate_keys"].append(check_key(filtered_data["qualifying_results"], ["raceId", "positionDisplayOrder"]))

    key_audit["pit_stops"]["candidate_keys"].append(check_key(filtered_data["pit_stops"], ["raceId", "driverId", "stop"]))
    key_audit["pit_stops"]["candidate_keys"].append(check_key(filtered_data["pit_stops"], ["raceId", "positionDisplayOrder"]))

    key_audit["driver_standings"]["candidate_keys"].append(check_key(filtered_data["driver_standings"], ["raceId", "driverId"]))
    key_audit["driver_standings"]["candidate_keys"].append(check_key(filtered_data["driver_standings"], ["raceId", "positionDisplayOrder"]))

    key_audit["constructor_standings"]["candidate_keys"].append(check_key(filtered_data["constructor_standings"], ["raceId", "constructorId"]))
    key_audit["constructor_standings"]["candidate_keys"].append(check_key(filtered_data["constructor_standings"], ["raceId", "constructorId", "engineManufacturerId"]))
    key_audit["constructor_standings"]["candidate_keys"].append(check_key(filtered_data["constructor_standings"], ["raceId", "positionDisplayOrder"]))

    # 5. Foreign-key relationship validation
    id_sets = {
        "circuits": set(r["id"] for r in filtered_data["circuits"]),
        "races": set(r["id"] for r in filtered_data["races"]),
        "drivers": set(r["id"] for r in filtered_data["drivers"]),
        "constructors": set(r["id"] for r in filtered_data["constructors"]),
    }

    # Also load raw engine-manufacturers & tyre-manufacturers IDs for secondary FK checks
    _, em_rows = read_csv(os.path.join(RAW_DIR, "f1db-engine-manufacturers.csv"))
    _, tm_rows = read_csv(os.path.join(RAW_DIR, "f1db-tyre-manufacturers.csv"))
    _, gp_rows = read_csv(os.path.join(RAW_DIR, "f1db-grands-prix.csv"))
    id_sets["engine_manufacturers"] = set(r["id"] for r in em_rows)
    id_sets["tyre_manufacturers"] = set(r["id"] for r in tm_rows)
    id_sets["grands_prix"] = set(r["id"] for r in gp_rows)

    fk_checks = [
        ("races", "circuitId", "circuits"),
        ("races", "grandPrixId", "grands_prix"),
        ("race_results", "raceId", "races"),
        ("race_results", "driverId", "drivers"),
        ("race_results", "constructorId", "constructors"),
        ("race_results", "engineManufacturerId", "engine_manufacturers"),
        ("race_results", "tyreManufacturerId", "tyre_manufacturers"),
        ("qualifying_results", "raceId", "races"),
        ("qualifying_results", "driverId", "drivers"),
        ("qualifying_results", "constructorId", "constructors"),
        ("qualifying_results", "engineManufacturerId", "engine_manufacturers"),
        ("qualifying_results", "tyreManufacturerId", "tyre_manufacturers"),
        ("pit_stops", "raceId", "races"),
        ("pit_stops", "driverId", "drivers"),
        ("pit_stops", "constructorId", "constructors"),
        ("pit_stops", "engineManufacturerId", "engine_manufacturers"),
        ("pit_stops", "tyreManufacturerId", "tyre_manufacturers"),
        ("driver_standings", "raceId", "races"),
        ("driver_standings", "driverId", "drivers"),
        ("constructor_standings", "raceId", "races"),
        ("constructor_standings", "constructorId", "constructors"),
        ("constructor_standings", "engineManufacturerId", "engine_manufacturers"),
    ]

    fk_audit = []
    for child_coll, fk_col, parent_coll in fk_checks:
        rows = filtered_data[child_coll]
        target_ids = id_sets[parent_coll]
        null_cnt = 0
        valid_cnt = 0
        orphan_ids = Counter()
        for r in rows:
            val = r[fk_col]
            if val == "" or val is None:
                null_cnt += 1
            elif val in target_ids:
                valid_cnt += 1
            else:
                orphan_ids[val] += 1
        fk_audit.append({
            "relationship": f"{child_coll}.{fk_col} -> {parent_coll}.id",
            "total_rows": len(rows),
            "non_null_checked": len(rows) - null_cnt,
            "null_fk_rows": null_cnt,
            "valid_references": valid_cnt,
            "orphan_references": sum(orphan_ids.values()),
            "missing_ids": dict(orphan_ids),
        })

    # 6. Validity, Unusual Values & Pit-Stop Deep Dive
    pit_rows = filtered_data["pit_stops"]
    pit_times = [int(r["timeMillis"]) for r in pit_rows if r["timeMillis"] != ""]
    pit_null_time = sum(1 for r in pit_rows if r["timeMillis"] == "")
    pit_by_year = defaultdict(list)
    for r in pit_rows:
        if r["timeMillis"] != "":
            pit_by_year[int(r["year"])].append(int(r["timeMillis"]))

    pit_sorted = sorted(pit_times)
    n_pit = len(pit_sorted)

    def pct(arr, p):
        idx = int(round((p / 100.0) * (len(arr) - 1)))
        return arr[idx]

    top_10_pit = sorted(
        [
            {
                "raceId": r["raceId"],
                "year": r["year"],
                "round": r["round"],
                "driverId": r["driverId"],
                "constructorId": r["constructorId"],
                "stop": r["stop"],
                "lap": r["lap"],
                "time": r["time"],
                "timeMillis": int(r["timeMillis"]),
            }
            for r in pit_rows
            if r["timeMillis"] != ""
        ],
        key=lambda x: x["timeMillis"],
        reverse=True,
    )[:15]

    min_5_pit = sorted(
        [
            {
                "raceId": r["raceId"],
                "year": r["year"],
                "round": r["round"],
                "driverId": r["driverId"],
                "constructorId": r["constructorId"],
                "stop": r["stop"],
                "lap": r["lap"],
                "time": r["time"],
                "timeMillis": int(r["timeMillis"]),
            }
            for r in pit_rows
            if r["timeMillis"] != ""
        ],
        key=lambda x: x["timeMillis"],
    )[:10]

    pit_audit = {
        "total_rows": len(pit_rows),
        "non_null_timeMillis": n_pit,
        "null_timeMillis": pit_null_time,
        "min_ms": pit_sorted[0] if n_pit else None,
        "p5_ms": pct(pit_sorted, 5) if n_pit else None,
        "median_ms": statistics.median(pit_sorted) if n_pit else None,
        "mean_ms": round(statistics.mean(pit_sorted), 2) if n_pit else None,
        "p95_ms": pct(pit_sorted, 95) if n_pit else None,
        "p99_ms": pct(pit_sorted, 99) if n_pit else None,
        "max_ms": pit_sorted[-1] if n_pit else None,
        "gt_60s_count": sum(1 for x in pit_sorted if x > 60000),
        "gt_120s_count": sum(1 for x in pit_sorted if x > 120000),
        "gt_300s_count": sum(1 for x in pit_sorted if x > 300000),
        "gt_1000s_count": sum(1 for x in pit_sorted if x > 1000000),
        "lt_10s_count": sum(1 for x in pit_sorted if x < 10000),
        "by_year_summary": {
            str(y): {
                "count": len(vals),
                "min_ms": min(vals),
                "median_ms": statistics.median(vals),
                "max_ms": max(vals),
                "gt_60s": sum(1 for v in vals if v > 60000),
            }
            for y, vals in sorted(pit_by_year.items())
        },
        "top_15_longest": top_10_pit,
        "bottom_10_shortest": min_5_pit,
    }

    # Check unusual values across race_results
    rr = filtered_data["race_results"]
    pos_text_counts = Counter(r["positionText"] for r in rr if not r["positionText"].isdigit())
    neg_positions_gained = [int(r["positionsGained"]) for r in rr if r["positionsGained"] != "" and int(r["positionsGained"]) < 0]
    points_vals = sorted(set(float(r["points"]) for r in rr if r["points"] != ""))
    half_points_races = sorted(set((r["raceId"], r["year"], r["round"]) for r in rr if r["points"] != "" and float(r["points"]) % 1 != 0))
    max_points_rows = [
        {"raceId": r["raceId"], "year": r["year"], "driverId": r["driverId"], "points": float(r["points"])}
        for r in rr
        if r["points"] != "" and float(r["points"]) > 26
    ]
    pit_stops_null_in_rr = sum(1 for r in rr if r["pitStops"] == "")
    pit_stops_zero_in_rr = sum(1 for r in rr if r["pitStops"] == "0")

    unusual_audit = {
        "race_results_non_numeric_positionText": dict(pos_text_counts),
        "race_results_negative_positionsGained_count": len(neg_positions_gained),
        "race_results_min_positionsGained": min(neg_positions_gained) if neg_positions_gained else None,
        "race_results_distinct_points": points_vals,
        "race_results_half_point_races": half_points_races,
        "race_results_points_gt_26": max_points_rows,
        "race_results_pitStops_null_count": pit_stops_null_in_rr,
        "race_results_pitStops_zero_count": pit_stops_zero_in_rr,
        "races_per_year": dict(sorted(Counter(int(r["year"]) for r in filtered_data["races"]).items())),
    }

    output = {
        "filtering_report": filtering_report,
        "missing_audit": missing_audit,
        "key_audit": key_audit,
        "fk_audit": fk_audit,
        "pit_audit": pit_audit,
        "unusual_audit": unusual_audit,
    }

    out_json = os.path.join(EVIDENCE_DIR, "audit_metrics.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print("Filtering & audit complete. Summary:")
    for coll, info in filtering_report.items():
        print(f"  {coll:22s}: raw={info['original_rows']:6d} -> filtered={info['filtered_rows']:5d} (excluded={info['excluded_rows']:5d})")
    print(f"Saved evidence JSON to {out_json}")


if __name__ == "__main__":
    main()
