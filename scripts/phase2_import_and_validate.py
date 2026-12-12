"""
Phase 2 MongoDB Import, Indexing & Relationship Validation Script
----------------------------------------------------------------
Connects to local MongoDB (127.0.0.1:27017), creates database
`f1_analytics_2015_2026`, imports the 9 processed 2015-2026 CSVs
with explicit BSON types and preserved nulls, creates required
unique and supporting indexes, and validates all relationships
including $lookup demonstrations.
"""

import csv
import json
import os
from pymongo import ASCENDING, MongoClient

ROOT = r"c:\Users\yasha\DBMS-Individual-Assignment-1\project"
PROC_DIR = os.path.join(ROOT, "data", "processed", "2015-2026")
AUDIT_JSON = os.path.join(ROOT, "documentation", "phase-1", "evidence", "audit_metrics.json")
OUT_DIR = os.path.join(ROOT, "documentation", "phase-2", "evidence")
os.makedirs(OUT_DIR, exist_ok=True)

DB_NAME = "f1_analytics_2015_2026"

COLLECTIONS = [
    ("drivers", "f1db-drivers.csv", 59),
    ("constructors", "f1db-constructors.csv", 23),
    ("circuits", "f1db-circuits.csv", 33),
    ("races", "f1db-races.csv", 256),
    ("race_results", "f1db-races-race-results.csv", 5207),
    ("qualifying_results", "f1db-races-qualifying-results.csv", 5190),
    ("pit_stops", "f1db-races-pit-stops.csv", 9117),
    ("driver_standings", "f1db-races-driver-standings.csv", 5364),
    ("constructor_standings", "f1db-races-constructor-standings.csv", 2599),
]

# Force string for text/code fields even if some rows look numeric
FORCE_STRING = {
    "id", "driverId", "constructorId", "circuitId", "grandPrixId",
    "circuitLayoutId", "engineManufacturerId", "tyreManufacturerId",
    "countryId", "countryOfBirthCountryId", "nationalityCountryId",
    "secondNationalityCountryId", "positionText", "qualificationPositionText",
    "gridPositionText", "date", "time", "timePenalty", "gap", "interval",
    "q1", "q2", "q3", "abbreviation", "officialName", "name", "fullName",
}


def convert_value(col_name, raw_val, inferred_type):
    if raw_val == "" or raw_val is None:
        return None
    if col_name in FORCE_STRING and col_name not in ("id",) and col_name != "raceId":
        # Note: races.id and raceId are numeric in F1DB; drivers/constructors/circuits.id are slugs
        return str(raw_val)
    if inferred_type == "boolean":
        return raw_val == "true"
    if inferred_type == "integer":
        return int(raw_val)
    if inferred_type == "float":
        return float(raw_val)
    return str(raw_val)


def main():
    with open(AUDIT_JSON, "r", encoding="utf-8") as f:
        missing_audit = json.load(f)["missing_audit"]

    client = MongoClient("mongodb://127.0.0.1:27017")
    db = client[DB_NAME]

    # Cleanly reset only f1_analytics_2015_2026 collections if re-run
    for coll_name, _, _ in COLLECTIONS:
        if coll_name in db.list_collection_names():
            db[coll_name].drop()

    import_results = []
    sample_docs = {}

    for coll_name, fname, expected_count in COLLECTIONS:
        csv_path = os.path.join(PROC_DIR, fname)
        col_meta = missing_audit[coll_name]["columns"]

        docs = []
        with open(csv_path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                doc = {}
                for k, v in row.items():
                    inferred = col_meta[k]["observed_type"]
                    # Keep races.id as integer, slug ids as string
                    if k == "id" and inferred == "integer":
                        doc[k] = int(v) if v != "" else None
                    elif k == "id":
                        doc[k] = str(v) if v != "" else None
                    else:
                        doc[k] = convert_value(k, v, inferred)
                docs.append(doc)

        if docs:
            db[coll_name].insert_many(docs)

        actual_count = db[coll_name].count_documents({})
        assert actual_count == expected_count, f"{coll_name}: expected {expected_count}, got {actual_count}"

        import_results.append({
            "collection": coll_name,
            "source_csv": fname,
            "expected_count": expected_count,
            "actual_count": actual_count,
            "status": "PASS" if actual_count == expected_count else "FAIL",
        })

        # Capture 1 representative doc (excluding _id) and BSON type map
        rep = db[coll_name].find_one({}, {"_id": 0})
        sample_docs[coll_name] = {
            "sample": rep,
            "types": {k: type(v).__name__ for k, v in rep.items()},
        }

    # Verify null preservation in race_results & qualifying_results
    null_checks = {
        "race_results_null_positionNumber": db.race_results.count_documents({"positionNumber": None}),
        "race_results_zero_positionNumber": db.race_results.count_documents({"positionNumber": 0}),
        "race_results_null_points": db.race_results.count_documents({"points": None}),
        "race_results_zero_points": db.race_results.count_documents({"points": 0}),
        "qualifying_results_null_q2Millis": db.qualifying_results.count_documents({"q2Millis": None}),
        "qualifying_results_null_q3Millis": db.qualifying_results.count_documents({"q3Millis": None}),
    }

    # Create required unique and supporting indexes
    index_specs = {
        "drivers": [([("id", ASCENDING)], {"unique": True, "name": "uniq_driver_id"})],
        "constructors": [([("id", ASCENDING)], {"unique": True, "name": "uniq_constructor_id"})],
        "circuits": [([("id", ASCENDING)], {"unique": True, "name": "uniq_circuit_id"})],
        "races": [
            ([("id", ASCENDING)], {"unique": True, "name": "uniq_race_id"}),
            ([("year", ASCENDING), ("round", ASCENDING)], {"unique": True, "name": "uniq_year_round"}),
        ],
        "race_results": [
            ([("raceId", ASCENDING), ("driverId", ASCENDING)], {"unique": True, "name": "uniq_race_driver"}),
            ([("year", ASCENDING), ("driverId", ASCENDING)], {"unique": False, "name": "idx_year_driver"}),
            ([("year", ASCENDING), ("constructorId", ASCENDING)], {"unique": False, "name": "idx_year_constructor"}),
        ],
        "qualifying_results": [
            ([("raceId", ASCENDING), ("driverId", ASCENDING)], {"unique": True, "name": "uniq_qual_race_driver"}),
            ([("year", ASCENDING), ("driverId", ASCENDING)], {"unique": False, "name": "idx_qual_year_driver"}),
        ],
        "pit_stops": [
            ([("raceId", ASCENDING), ("driverId", ASCENDING), ("stop", ASCENDING)], {"unique": True, "name": "uniq_pit_race_driver_stop"}),
            ([("year", ASCENDING), ("constructorId", ASCENDING)], {"unique": False, "name": "idx_pit_year_constructor"}),
            ([("year", ASCENDING), ("raceId", ASCENDING)], {"unique": False, "name": "idx_pit_year_race"}),
        ],
        "driver_standings": [
            ([("raceId", ASCENDING), ("driverId", ASCENDING)], {"unique": True, "name": "uniq_ds_race_driver"}),
            ([("year", ASCENDING), ("driverId", ASCENDING)], {"unique": False, "name": "idx_ds_year_driver"}),
        ],
        "constructor_standings": [
            ([("raceId", ASCENDING), ("constructorId", ASCENDING)], {"unique": True, "name": "uniq_cs_race_constructor"}),
            ([("year", ASCENDING), ("constructorId", ASCENDING)], {"unique": False, "name": "idx_cs_year_constructor"}),
        ],
    }

    index_results = {}
    for coll_name, specs in index_specs.items():
        created = []
        for keys, opts in specs:
            name = db[coll_name].create_index(keys, **opts)
            created.append({"name": name, "keys": keys, "unique": opts["unique"]})
        index_results[coll_name] = created

    # Validate relationships via $lookup in MongoDB
    fk_pipelines = [
        ("races.circuitId -> circuits.id", "races", "circuitId", "circuits", "id"),
        ("race_results.raceId -> races.id", "race_results", "raceId", "races", "id"),
        ("race_results.driverId -> drivers.id", "race_results", "driverId", "drivers", "id"),
        ("race_results.constructorId -> constructors.id", "race_results", "constructorId", "constructors", "id"),
        ("qualifying_results.raceId -> races.id", "qualifying_results", "raceId", "races", "id"),
        ("qualifying_results.driverId -> drivers.id", "qualifying_results", "driverId", "drivers", "id"),
        ("qualifying_results.constructorId -> constructors.id", "qualifying_results", "constructorId", "constructors", "id"),
        ("pit_stops.raceId -> races.id", "pit_stops", "raceId", "races", "id"),
        ("pit_stops.driverId -> drivers.id", "pit_stops", "driverId", "drivers", "id"),
        ("pit_stops.constructorId -> constructors.id", "pit_stops", "constructorId", "constructors", "id"),
        ("driver_standings.raceId -> races.id", "driver_standings", "raceId", "races", "id"),
        ("driver_standings.driverId -> drivers.id", "driver_standings", "driverId", "drivers", "id"),
        ("constructor_standings.raceId -> races.id", "constructor_standings", "raceId", "races", "id"),
        ("constructor_standings.constructorId -> constructors.id", "constructor_standings", "constructorId", "constructors", "id"),
    ]

    relationship_results = []
    for label, child, local_f, parent, foreign_f in fk_pipelines:
        res = list(db[child].aggregate([
            {"$lookup": {"from": parent, "localField": local_f, "foreignField": foreign_f, "as": "matched"}},
            {"$match": {"matched": {"$size": 0}}},
            {"$count": "orphans"},
        ]))
        orphans = res[0]["orphans"] if res else 0
        total = db[child].count_documents({})
        relationship_results.append({
            "relationship": label,
            "total_docs": total,
            "orphans": orphans,
            "status": "PASS" if orphans == 0 else "FAIL",
        })

    # Demo 1: Single-field $lookup (race_results -> drivers & races)
    demo_single_lookup = list(db.race_results.aggregate([
        {"$match": {"raceId": 917, "positionNumber": {"$lte": 3}}},
        {"$lookup": {"from": "drivers", "localField": "driverId", "foreignField": "id", "as": "driver"}},
        {"$unwind": "$driver"},
        {"$lookup": {"from": "races", "localField": "raceId", "foreignField": "id", "as": "race"}},
        {"$unwind": "$race"},
        {"$project": {"_id": 0, "race": "$race.officialName", "positionNumber": 1, "driverName": "$driver.name", "constructorId": 1, "points": 1}},
        {"$sort": {"positionNumber": 1}},
    ]))

    # Demo 2: Two-field $lookup pipeline (race_results + qualifying_results on BOTH raceId and driverId)
    demo_two_field_lookup = list(db.race_results.aggregate([
        {"$match": {"raceId": 917, "positionNumber": {"$lte": 5}}},
        {
            "$lookup": {
                "from": "qualifying_results",
                "let": {"rId": "$raceId", "dId": "$driverId"},
                "pipeline": [
                    {
                        "$match": {
                            "$expr": {
                                "$and": [
                                    {"$eq": ["$raceId", "$$rId"]},
                                    {"$eq": ["$driverId", "$$dId"]},
                                ]
                            }
                        }
                    },
                    {"$project": {"_id": 0, "qualPos": "$positionNumber", "q3": 1, "q3Millis": 1}},
                ],
                "as": "qual",
            }
        },
        {"$unwind": {"path": "$qual", "preserveNullAndEmptyArrays": True}},
        {
            "$project": {
                "_id": 0,
                "raceId": 1,
                "driverId": 1,
                "qualPos": "$qual.qualPos",
                "gridPos": "$gridPositionNumber",
                "racePos": "$positionNumber",
                "positionsGained": 1,
                "q3": "$qual.q3",
            }
        },
        {"$sort": {"racePos": 1}},
    ]))

    out = {
        "database": DB_NAME,
        "import_results": import_results,
        "null_checks": null_checks,
        "sample_docs": sample_docs,
        "index_results": index_results,
        "relationship_results": relationship_results,
        "demo_single_lookup": demo_single_lookup,
        "demo_two_field_lookup": demo_two_field_lookup,
    }

    out_path = os.path.join(OUT_DIR, "phase2_verification.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("Phase 2 MongoDB import, indexing & validation complete:")
    for r in import_results:
        print(f"  {r['collection']:22s}: {r['actual_count']:5d}/{r['expected_count']:5d} [{r['status']}]")
    print(f"Orphans across all 14 FK checks: {sum(r['orphans'] for r in relationship_results)}")
    print(f"Saved verification JSON to {out_path}")


if __name__ == "__main__":
    main()
