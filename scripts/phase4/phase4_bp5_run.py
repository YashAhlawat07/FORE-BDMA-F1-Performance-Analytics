"""
Phase 4 (BP5) Read-Only Verification & MongoDB Aggregation Runner
-----------------------------------------------------------------
Executes pre-analysis verification and BP5_Q1 through BP5_Q4 against
`f1_analytics_2015_2026` (127.0.0.1:27017) without modifying any database
documents, indexes, or BP1-BP4 outputs.
"""

import json
import os
from pymongo import MongoClient

ROOT = r"c:\Users\yasha\DBMS-Individual-Assignment-1\project\documentation\phase-4"
OUT_DIR = os.path.join(ROOT, "outputs")
os.makedirs(OUT_DIR, exist_ok=True)

client = MongoClient("mongodb://127.0.0.1:27017")
db = client["f1_analytics_2015_2026"]


def run_pre_analysis_checks():
    counts = {c: db[c].count_documents({}) for c in sorted(db.list_collection_names())}
    user_indexes = sum(
        len([i for i in db[c].list_indexes() if i["name"] != "_id_"])
        for c in counts
    )

    # Check join race_results.raceId -> races.id
    orphans = list(db.race_results.aggregate([
        {"$lookup": {"from": "races", "localField": "raceId", "foreignField": "id", "as": "r"}},
        {"$match": {"r": {"$size": 0}}},
        {"$count": "orphans"},
    ]))
    orphan_count = orphans[0]["orphans"] if orphans else 0

    races_nulls = {f: db.races.count_documents({f: None}) for f in ["id", "circuitId", "circuitType", "courseLength", "turns"]}
    rr_nulls = {f: db.race_results.count_documents({f: None}) for f in ["raceId", "driverId", "positionNumber", "positionText", "gridPositionNumber", "points", "positionsGained"]}
    status_breakdown = list(db.race_results.aggregate([
        {"$match": {"positionNumber": None}},
        {"$group": {"_id": "$positionText", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
    ]))

    # Inspect courseLength & turns distribution
    races_docs = list(db.races.find({}, {"_id": 0, "courseLength": 1, "turns": 1}))
    lengths = sorted(r["courseLength"] for r in races_docs)
    turns = sorted(r["turns"] for r in races_docs)

    dist = {
        "courseLength": {
            "min": lengths[0],
            "max": lengths[-1],
            "lt_4_5km": sum(x < 4.5 for x in lengths),
            "4_5_to_5_5km": sum(4.5 <= x <= 5.5 for x in lengths),
            "gt_5_5km": sum(x > 5.5 for x in lengths),
        },
        "turns": {
            "min": turns[0],
            "max": turns[-1],
            "le_14": sum(x <= 14 for x in turns),
            "15_to_18": sum(15 <= x <= 18 for x in turns),
            "ge_19": sum(x >= 19 for x in turns),
        },
    }

    report = {
        "collection_counts": counts,
        "total_documents": sum(counts.values()),
        "user_indexes_count": user_indexes,
        "race_results_to_races_orphans": orphan_count,
        "races_nulls": races_nulls,
        "race_results_nulls": rr_nulls,
        "non_classified_status_breakdown": status_breakdown,
        "distributions": dist,
    }
    with open(os.path.join(OUT_DIR, "bp5_pre_analysis_verification.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    return report


QUERIES = {
    "BP5_Q1_circuit_characteristics": (
        "races",
        [
            {
                "$group": {
                    "_id": "$circuitType",
                    "racesCount": {"$sum": 1},
                    "circuitsSet": {"$addToSet": "$circuitId"},
                    "avgCourseLengthKm": {"$avg": "$courseLength"},
                    "minCourseLengthKm": {"$min": "$courseLength"},
                    "maxCourseLengthKm": {"$max": "$courseLength"},
                    "avgTurns": {"$avg": "$turns"},
                    "minTurns": {"$min": "$turns"},
                    "maxTurns": {"$max": "$turns"},
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "circuitType": "$_id",
                    "racesCount": 1,
                    "uniqueCircuits": {"$size": "$circuitsSet"},
                    "avgCourseLengthKm": {"$round": ["$avgCourseLengthKm", 3]},
                    "minCourseLengthKm": {"$round": ["$minCourseLengthKm", 3]},
                    "maxCourseLengthKm": {"$round": ["$maxCourseLengthKm", 3]},
                    "avgTurns": {"$round": ["$avgTurns", 2]},
                    "minTurns": 1,
                    "maxTurns": 1,
                }
            },
            {"$sort": {"racesCount": -1}},
        ],
    ),
    "BP5_Q2_circuit_type_race_outcomes": (
        "race_results",
        [
            {"$lookup": {"from": "races", "localField": "raceId", "foreignField": "id", "as": "race"}},
            {"$unwind": "$race"},
            {
                "$group": {
                    "_id": "$race.circuitType",
                    "totalEntries": {"$sum": 1},
                    "starts": {"$sum": {"$cond": [{"$in": ["$positionText", ["DNS", "DNP"]]}, 0, 1]}},
                    "classifiedFinishes": {"$sum": {"$cond": [{"$ne": ["$positionNumber", None]}, 1, 0]}},
                    "nonClassifiedTotal": {"$sum": {"$cond": [{"$eq": ["$positionNumber", None]}, 1, 0]}},
                    "dnfCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DNF"]}, 1, 0]}},
                    "dnsCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DNS"]}, 1, 0]}},
                    "dsqCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DSQ"]}, 1, 0]}},
                    "dnpCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DNP"]}, 1, 0]}},
                    "ncCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "NC"]}, 1, 0]}},
                    "podiums": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 3]}]}, 1, 0]}},
                    "pointsScoringEntries": {"$sum": {"$cond": [{"$gt": [{"$ifNull": ["$points", 0]}, 0]}, 1, 0]}},
                    "avgFinishPos": {"$avg": "$positionNumber"},
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "circuitType": "$_id",
                    "totalEntries": 1,
                    "starts": 1,
                    "classifiedFinishes": 1,
                    "nonClassifiedTotal": 1,
                    "dnfCount": 1,
                    "dnsCount": 1,
                    "dsqCount": 1,
                    "dnpCount": 1,
                    "ncCount": 1,
                    "podiums": 1,
                    "pointsScoringEntries": 1,
                    "avgFinishPos": {"$round": ["$avgFinishPos", 2]},
                    "podiumRateOfStartsPct": {"$round": [{"$multiply": [{"$divide": ["$podiums", "$starts"]}, 100]}, 2]},
                    "pointsScoringRateOfStartsPct": {"$round": [{"$multiply": [{"$divide": ["$pointsScoringEntries", "$starts"]}, 100]}, 2]},
                    "nonClassifiedRateOfEntriesPct": {"$round": [{"$multiply": [{"$divide": ["$nonClassifiedTotal", "$totalEntries"]}, 100]}, 2]},
                    "dnfRateOfStartsPct": {"$round": [{"$multiply": [{"$divide": ["$dnfCount", "$starts"]}, 100]}, 2]},
                }
            },
            {"$sort": {"totalEntries": -1}},
        ],
    ),
    "BP5_Q3_circuit_type_position_changes": (
        "race_results",
        [
            {"$match": {"positionNumber": {"$ne": None}, "gridPositionNumber": {"$ne": None}}},
            {"$lookup": {"from": "races", "localField": "raceId", "foreignField": "id", "as": "race"}},
            {"$unwind": "$race"},
            {"$addFields": {"calcGained": {"$subtract": ["$gridPositionNumber", "$positionNumber"]}}},
            {
                "$group": {
                    "_id": "$race.circuitType",
                    "sampleSize": {"$sum": 1},
                    "avgPositionsGained": {"$avg": "$calcGained"},
                    "medianPositionsGained": {"$median": {"input": "$calcGained", "method": "approximate"}},
                    "gainedCount": {"$sum": {"$cond": [{"$gt": ["$calcGained", 0]}, 1, 0]}},
                    "lostCount": {"$sum": {"$cond": [{"$lt": ["$calcGained", 0]}, 1, 0]}},
                    "sameCount": {"$sum": {"$cond": [{"$eq": ["$calcGained", 0]}, 1, 0]}},
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "circuitType": "$_id",
                    "sampleSize": 1,
                    "avgPositionsGained": {"$round": ["$avgPositionsGained", 3]},
                    "medianPositionsGained": {"$round": ["$medianPositionsGained", 2]},
                    "gainedCount": 1,
                    "lostCount": 1,
                    "sameCount": 1,
                    "gainedPct": {"$round": [{"$multiply": [{"$divide": ["$gainedCount", "$sampleSize"]}, 100]}, 1]},
                    "lostPct": {"$round": [{"$multiply": [{"$divide": ["$lostCount", "$sampleSize"]}, 100]}, 1]},
                    "samePct": {"$round": [{"$multiply": [{"$divide": ["$sameCount", "$sampleSize"]}, 100]}, 1]},
                }
            },
            {"$sort": {"sampleSize": -1}},
        ],
    ),
    "BP5_Q4A_track_length_bands": (
        "race_results",
        [
            {"$lookup": {"from": "races", "localField": "raceId", "foreignField": "id", "as": "race"}},
            {"$unwind": "$race"},
            {
                "$addFields": {
                    "lengthBand": {
                        "$switch": {
                            "branches": [
                                {"case": {"$lt": ["$race.courseLength", 4.5]}, "then": "Short (< 4.5 km)"},
                                {"case": {"$lte": ["$race.courseLength", 5.5]}, "then": "Medium (4.5 - 5.5 km)"},
                            ],
                            "default": "Long (> 5.5 km)",
                        }
                    },
                    "sortOrder": {
                        "$switch": {
                            "branches": [
                                {"case": {"$lt": ["$race.courseLength", 4.5]}, "then": 1},
                                {"case": {"$lte": ["$race.courseLength", 5.5]}, "then": 2},
                            ],
                            "default": 3,
                        }
                    },
                    "validMove": {
                        "$and": [
                            {"$ne": ["$positionNumber", None]},
                            {"$ne": ["$gridPositionNumber", None]},
                        ]
                    },
                }
            },
            {
                "$group": {
                    "_id": {"band": "$lengthBand", "order": "$sortOrder"},
                    "racesSet": {"$addToSet": "$raceId"},
                    "totalEntries": {"$sum": 1},
                    "actualStarts": {"$sum": {"$cond": [{"$in": ["$positionText", ["DNS", "DNP"]]}, 0, 1]}},
                    "validMoveCount": {"$sum": {"$cond": ["$validMove", 1, 0]}},
                    "avgPositionsGained": {
                        "$avg": {"$cond": ["$validMove", {"$subtract": ["$gridPositionNumber", "$positionNumber"]}, None]}
                    },
                    "dnfCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DNF"]}, 1, 0]}},
                    "avgFinishPos": {"$avg": "$positionNumber"},
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "sortOrder": "$_id.order",
                    "lengthBand": "$_id.band",
                    "racesCount": {"$size": "$racesSet"},
                    "totalEntries": 1,
                    "actualStarts": 1,
                    "validMoveCount": 1,
                    "avgPositionsGained": {"$round": ["$avgPositionsGained", 3]},
                    "avgFinishPos": {"$round": ["$avgFinishPos", 2]},
                    "dnfCount": 1,
                    "dnfRatePct": {"$round": [{"$multiply": [{"$divide": ["$dnfCount", "$actualStarts"]}, 100]}, 2]},
                }
            },
            {"$sort": {"sortOrder": 1}},
        ],
    ),
    "BP5_Q4B_turn_count_bands": (
        "race_results",
        [
            {"$lookup": {"from": "races", "localField": "raceId", "foreignField": "id", "as": "race"}},
            {"$unwind": "$race"},
            {
                "$addFields": {
                    "turnsBand": {
                        "$switch": {
                            "branches": [
                                {"case": {"$lte": ["$race.turns", 14]}, "then": "Low (<= 14 turns)"},
                                {"case": {"$lte": ["$race.turns", 18]}, "then": "Medium (15 - 18 turns)"},
                            ],
                            "default": "High (>= 19 turns)",
                        }
                    },
                    "sortOrder": {
                        "$switch": {
                            "branches": [
                                {"case": {"$lte": ["$race.turns", 14]}, "then": 1},
                                {"case": {"$lte": ["$race.turns", 18]}, "then": 2},
                            ],
                            "default": 3,
                        }
                    },
                    "validMove": {
                        "$and": [
                            {"$ne": ["$positionNumber", None]},
                            {"$ne": ["$gridPositionNumber", None]},
                        ]
                    },
                }
            },
            {
                "$group": {
                    "_id": {"band": "$turnsBand", "order": "$sortOrder"},
                    "racesSet": {"$addToSet": "$raceId"},
                    "totalEntries": {"$sum": 1},
                    "actualStarts": {"$sum": {"$cond": [{"$in": ["$positionText", ["DNS", "DNP"]]}, 0, 1]}},
                    "validMoveCount": {"$sum": {"$cond": ["$validMove", 1, 0]}},
                    "avgPositionsGained": {
                        "$avg": {"$cond": ["$validMove", {"$subtract": ["$gridPositionNumber", "$positionNumber"]}, None]}
                    },
                    "dnfCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DNF"]}, 1, 0]}},
                    "avgFinishPos": {"$avg": "$positionNumber"},
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "sortOrder": "$_id.order",
                    "turnsBand": "$_id.band",
                    "racesCount": {"$size": "$racesSet"},
                    "totalEntries": 1,
                    "actualStarts": 1,
                    "validMoveCount": 1,
                    "avgPositionsGained": {"$round": ["$avgPositionsGained", 3]},
                    "avgFinishPos": {"$round": ["$avgFinishPos", 2]},
                    "dnfCount": 1,
                    "dnfRatePct": {"$round": [{"$multiply": [{"$divide": ["$dnfCount", "$actualStarts"]}, 100]}, 2]},
                }
            },
            {"$sort": {"sortOrder": 1}},
        ],
    ),
}


def main():
    pre = run_pre_analysis_checks()
    print("Pre-analysis:", json.dumps(pre["distributions"], indent=2))
    print("Orphans:", pre["race_results_to_races_orphans"])

    summary = {}
    for qid, (coll, pipeline) in QUERIES.items():
        res = list(db[coll].aggregate(pipeline))
        out_path = os.path.join(OUT_DIR, f"{qid}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump({"query_id": qid, "collection": coll, "pipeline": pipeline, "result_count": len(res), "results": res}, f, indent=2)
        summary[qid] = res
        print(f"=== {qid} ({len(res)} rows) ===")
        for r in res:
            print(" ", r)

    with open(os.path.join(OUT_DIR, "bp5_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
