"""
Phase 3 MongoDB Aggregation Runner
----------------------------------
Executes read-only MongoDB aggregation pipelines against `f1_analytics_2015_2026`
for Business Problems 1-4 and exports verified JSON outputs to
project/documentation/phase-3/outputs/.
"""

import json
import os
from pymongo import MongoClient

ROOT = r"c:\Users\yasha\DBMS-Individual-Assignment-1\project"
OUT_DIR = os.path.join(ROOT, "documentation", "phase-3", "outputs")
os.makedirs(OUT_DIR, exist_ok=True)

client = MongoClient("mongodb://127.0.0.1:27017")
db = client["f1_analytics_2015_2026"]

QUERIES = {
    # ---------------- BP1: DRIVER PERFORMANCE ----------------
    "BP1_Q1_driver_leaderboard": (
        "race_results",
        [
            {
                "$group": {
                    "_id": "$driverId",
                    "entries": {"$sum": 1},
                    "starts": {"$sum": {"$cond": [{"$in": ["$positionText", ["DNS", "DNP"]]}, 0, 1]}},
                    "classifiedFinishes": {"$sum": {"$cond": [{"$ne": ["$positionNumber", None]}, 1, 0]}},
                    "dnfCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DNF"]}, 1, 0]}},
                    "dnsCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DNS"]}, 1, 0]}},
                    "dsqCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DSQ"]}, 1, 0]}},
                    "ncCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "NC"]}, 1, 0]}},
                    "wins": {"$sum": {"$cond": [{"$eq": ["$positionNumber", 1]}, 1, 0]}},
                    "podiums": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 3]}]}, 1, 0]}},
                    "totalGPPoints": {"$sum": {"$ifNull": ["$points", 0]}},
                    "avgFinishPos": {"$avg": "$positionNumber"},
                }
            },
            {"$lookup": {"from": "drivers", "localField": "_id", "foreignField": "id", "as": "driver"}},
            {"$unwind": "$driver"},
            {
                "$project": {
                    "_id": 0,
                    "driverId": "$_id",
                    "driverName": "$driver.name",
                    "entries": 1,
                    "starts": 1,
                    "classifiedFinishes": 1,
                    "dnfCount": 1,
                    "dnsCount": 1,
                    "dsqCount": 1,
                    "ncCount": 1,
                    "wins": 1,
                    "podiums": 1,
                    "totalGPPoints": {"$round": ["$totalGPPoints", 1]},
                    "pointsPerStart": {"$round": [{"$cond": [{"$gt": ["$starts", 0]}, {"$divide": ["$totalGPPoints", "$starts"]}, 0]}, 2]},
                    "avgFinishPos": {"$round": ["$avgFinishPos", 2]},
                }
            },
            {"$sort": {"totalGPPoints": -1, "wins": -1}},
            {"$limit": 20},
        ],
    ),
    "BP1_Q2_driver_consistency_min50": (
        "race_results",
        [
            {
                "$group": {
                    "_id": "$driverId",
                    "starts": {"$sum": {"$cond": [{"$in": ["$positionText", ["DNS", "DNP"]]}, 0, 1]}},
                    "classifiedFinishes": {"$sum": {"$cond": [{"$ne": ["$positionNumber", None]}, 1, 0]}},
                    "dnfCount": {"$sum": {"$cond": [{"$eq": ["$positionText", "DNF"]}, 1, 0]}},
                    "top10Finishes": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 10]}]}, 1, 0]}},
                    "wins": {"$sum": {"$cond": [{"$eq": ["$positionNumber", 1]}, 1, 0]}},
                    "podiums": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 3]}]}, 1, 0]}},
                    "totalGPPoints": {"$sum": {"$ifNull": ["$points", 0]}},
                    "avgFinishPos": {"$avg": "$positionNumber"},
                    "stdDevFinishPos": {"$stdDevPop": "$positionNumber"},
                }
            },
            {"$match": {"starts": {"$gte": 50}}},
            {"$lookup": {"from": "drivers", "localField": "_id", "foreignField": "id", "as": "driver"}},
            {"$unwind": "$driver"},
            {
                "$project": {
                    "_id": 0,
                    "driverId": "$_id",
                    "driverName": "$driver.name",
                    "starts": 1,
                    "wins": 1,
                    "podiums": 1,
                    "top10Finishes": 1,
                    "top10RatePct": {"$round": [{"$multiply": [{"$divide": ["$top10Finishes", "$starts"]}, 100]}, 1]},
                    "classifiedRatePct": {"$round": [{"$multiply": [{"$divide": ["$classifiedFinishes", "$starts"]}, 100]}, 1]},
                    "dnfRatePct": {"$round": [{"$multiply": [{"$divide": ["$dnfCount", "$starts"]}, 100]}, 1]},
                    "pointsPerStart": {"$round": [{"$divide": ["$totalGPPoints", "$starts"]}, 2]},
                    "avgFinishPos": {"$round": ["$avgFinishPos", 2]},
                    "stdDevFinishPos": {"$round": ["$stdDevFinishPos", 2]},
                }
            },
            {"$sort": {"top10RatePct": -1, "avgFinishPos": 1}},
        ],
    ),
    "BP1_Q3_driver_season_trends_top6": (
        "race_results",
        [
            {
                "$match": {
                    "driverId": {
                        "$in": [
                            "max-verstappen",
                            "lewis-hamilton",
                            "charles-leclerc",
                            "lando-norris",
                            "valtteri-bottas",
                            "george-russell",
                        ]
                    }
                }
            },
            {
                "$group": {
                    "_id": {"year": "$year", "driverId": "$driverId"},
                    "starts": {"$sum": {"$cond": [{"$in": ["$positionText", ["DNS", "DNP"]]}, 0, 1]}},
                    "wins": {"$sum": {"$cond": [{"$eq": ["$positionNumber", 1]}, 1, 0]}},
                    "podiums": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 3]}]}, 1, 0]}},
                    "totalGPPoints": {"$sum": {"$ifNull": ["$points", 0]}},
                    "avgFinishPos": {"$avg": "$positionNumber"},
                }
            },
            {"$lookup": {"from": "drivers", "localField": "_id.driverId", "foreignField": "id", "as": "driver"}},
            {"$unwind": "$driver"},
            {
                "$project": {
                    "_id": 0,
                    "year": "$_id.year",
                    "driverId": "$_id.driverId",
                    "driverName": "$driver.name",
                    "starts": 1,
                    "wins": 1,
                    "podiums": 1,
                    "totalGPPoints": {"$round": ["$totalGPPoints", 1]},
                    "pointsPerStart": {"$round": [{"$cond": [{"$gt": ["$starts", 0]}, {"$divide": ["$totalGPPoints", "$starts"]}, 0]}, 2]},
                    "avgFinishPos": {"$round": ["$avgFinishPos", 2]},
                }
            },
            {"$sort": {"year": 1, "totalGPPoints": -1}},
        ],
    ),
    "BP1_Q4_driver_finish_distribution_top10": (
        "race_results",
        [
            {
                "$match": {
                    "driverId": {
                        "$in": [
                            "max-verstappen",
                            "lewis-hamilton",
                            "charles-leclerc",
                            "lando-norris",
                            "valtteri-bottas",
                            "sergio-perez",
                            "carlos-sainz-jr",
                            "george-russell",
                            "fernando-alonso",
                            "oscar-piastri",
                        ]
                    }
                }
            },
            {
                "$group": {
                    "_id": "$driverId",
                    "entries": {"$sum": 1},
                    "pos1": {"$sum": {"$cond": [{"$eq": ["$positionNumber", 1]}, 1, 0]}},
                    "pos2_3": {"$sum": {"$cond": [{"$in": ["$positionNumber", [2, 3]]}, 1, 0]}},
                    "pos4_10": {"$sum": {"$cond": [{"$and": [{"$gte": ["$positionNumber", 4]}, {"$lte": ["$positionNumber", 10]}]}, 1, 0]}},
                    "pos11Plus": {"$sum": {"$cond": [{"$gt": ["$positionNumber", 10]}, 1, 0]}},
                    "dnf": {"$sum": {"$cond": [{"$eq": ["$positionText", "DNF"]}, 1, 0]}},
                    "otherNonFinish": {"$sum": {"$cond": [{"$in": ["$positionText", ["DNS", "DNP", "DSQ", "NC"]]}, 1, 0]}},
                }
            },
            {"$lookup": {"from": "drivers", "localField": "_id", "foreignField": "id", "as": "driver"}},
            {"$unwind": "$driver"},
            {
                "$project": {
                    "_id": 0,
                    "driverId": "$_id",
                    "driverName": "$driver.name",
                    "entries": 1,
                    "pos1": 1,
                    "pos2_3": 1,
                    "pos4_10": 1,
                    "pos11Plus": 1,
                    "dnf": 1,
                    "otherNonFinish": 1,
                }
            },
            {"$sort": {"pos1": -1}},
        ],
    ),

    # ---------------- BP2: CONSTRUCTOR COMPETITIVENESS ----------------
    "BP2_Q1_constructor_leaderboard": (
        "race_results",
        [
            {
                "$group": {
                    "_id": "$constructorId",
                    "entries": {"$sum": 1},
                    "racesSet": {"$addToSet": "$raceId"},
                    "pointsScoringEntries": {"$sum": {"$cond": [{"$gt": [{"$ifNull": ["$points", 0]}, 0]}, 1, 0]}},
                    "wins": {"$sum": {"$cond": [{"$eq": ["$positionNumber", 1]}, 1, 0]}},
                    "podiums": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 3]}]}, 1, 0]}},
                    "totalGPPoints": {"$sum": {"$ifNull": ["$points", 0]}},
                }
            },
            {"$lookup": {"from": "constructors", "localField": "_id", "foreignField": "id", "as": "constructor"}},
            {"$unwind": "$constructor"},
            {
                "$project": {
                    "_id": 0,
                    "constructorId": "$_id",
                    "constructorName": "$constructor.name",
                    "racesParticipated": {"$size": "$racesSet"},
                    "entries": 1,
                    "wins": 1,
                    "podiums": 1,
                    "totalGPPoints": {"$round": ["$totalGPPoints", 1]},
                    "pointsPerRace": {"$round": [{"$divide": ["$totalGPPoints", {"$size": "$racesSet"}]}, 2]},
                    "pointsScoringEntryPct": {"$round": [{"$multiply": [{"$divide": ["$pointsScoringEntries", "$entries"]}, 100]}, 1]},
                }
            },
            {"$sort": {"totalGPPoints": -1}},
        ],
    ),
    "BP2_Q2_constructor_season_trends": (
        "race_results",
        [
            {
                "$group": {
                    "_id": {"year": "$year", "constructorId": "$constructorId"},
                    "racesSet": {"$addToSet": "$raceId"},
                    "wins": {"$sum": {"$cond": [{"$eq": ["$positionNumber", 1]}, 1, 0]}},
                    "podiums": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 3]}]}, 1, 0]}},
                    "seasonGPPoints": {"$sum": {"$ifNull": ["$points", 0]}},
                }
            },
            {"$lookup": {"from": "constructors", "localField": "_id.constructorId", "foreignField": "id", "as": "constructor"}},
            {"$unwind": "$constructor"},
            {
                "$project": {
                    "_id": 0,
                    "year": "$_id.year",
                    "constructorId": "$_id.constructorId",
                    "constructorName": "$constructor.name",
                    "races": {"$size": "$racesSet"},
                    "wins": 1,
                    "podiums": 1,
                    "seasonGPPoints": {"$round": ["$seasonGPPoints", 1]},
                    "pointsPerRace": {"$round": [{"$divide": ["$seasonGPPoints", {"$size": "$racesSet"}]}, 2]},
                }
            },
            {"$sort": {"year": 1, "seasonGPPoints": -1}},
        ],
    ),
    "BP2_Q3_constructor_era_comparison": (
        "race_results",
        [
            {
                "$addFields": {
                    "era": {"$cond": [{"$lte": ["$year", 2021]}, "2015-2021", "2022-2026"]}
                }
            },
            {
                "$group": {
                    "_id": {"constructorId": "$constructorId", "era": "$era"},
                    "racesSet": {"$addToSet": "$raceId"},
                    "wins": {"$sum": {"$cond": [{"$eq": ["$positionNumber", 1]}, 1, 0]}},
                    "podiums": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 3]}]}, 1, 0]}},
                    "totalGPPoints": {"$sum": {"$ifNull": ["$points", 0]}},
                }
            },
            {"$lookup": {"from": "constructors", "localField": "_id.constructorId", "foreignField": "id", "as": "constructor"}},
            {"$unwind": "$constructor"},
            {
                "$project": {
                    "_id": 0,
                    "constructorId": "$_id.constructorId",
                    "constructorName": "$constructor.name",
                    "era": "$_id.era",
                    "races": {"$size": "$racesSet"},
                    "wins": 1,
                    "podiums": 1,
                    "pointsPerRace": {"$round": [{"$divide": ["$totalGPPoints", {"$size": "$racesSet"}]}, 2]},
                }
            },
            {"$sort": {"constructorId": 1, "era": 1}},
        ],
    ),
    "BP2_Q4_driver_contribution_top4_teams": (
        "race_results",
        [
            {"$match": {"constructorId": {"$in": ["mercedes", "red-bull", "ferrari", "mclaren"]}}},
            {
                "$group": {
                    "_id": {"constructorId": "$constructorId", "driverId": "$driverId"},
                    "starts": {"$sum": {"$cond": [{"$in": ["$positionText", ["DNS", "DNP"]]}, 0, 1]}},
                    "wins": {"$sum": {"$cond": [{"$eq": ["$positionNumber", 1]}, 1, 0]}},
                    "podiums": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 3]}]}, 1, 0]}},
                    "driverPointsForTeam": {"$sum": {"$ifNull": ["$points", 0]}},
                }
            },
            {"$lookup": {"from": "drivers", "localField": "_id.driverId", "foreignField": "id", "as": "driver"}},
            {"$unwind": "$driver"},
            {
                "$project": {
                    "_id": 0,
                    "constructorId": "$_id.constructorId",
                    "driverId": "$_id.driverId",
                    "driverName": "$driver.name",
                    "starts": 1,
                    "wins": 1,
                    "podiums": 1,
                    "driverPointsForTeam": {"$round": ["$driverPointsForTeam", 1]},
                }
            },
            {"$sort": {"constructorId": 1, "driverPointsForTeam": -1}},
        ],
    ),

    # ---------------- BP3: QUALIFYING-TO-RACE CONVERSION ----------------
    "BP3_Q1_driver_conversion_min50": (
        "race_results",
        [
            {"$match": {"positionNumber": {"$ne": None}, "gridPositionNumber": {"$ne": None}}},
            {
                "$lookup": {
                    "from": "qualifying_results",
                    "let": {"rId": "$raceId", "dId": "$driverId"},
                    "pipeline": [
                        {"$match": {"$expr": {"$and": [{"$eq": ["$raceId", "$$rId"]}, {"$eq": ["$driverId", "$$dId"]}]}}},
                        {"$project": {"_id": 0, "qualPos": "$positionNumber"}},
                    ],
                    "as": "qual",
                }
            },
            {"$unwind": {"path": "$qual", "preserveNullAndEmptyArrays": True}},
            {"$addFields": {"calcGained": {"$subtract": ["$gridPositionNumber", "$positionNumber"]}}},
            {
                "$group": {
                    "_id": "$driverId",
                    "classifiedStarts": {"$sum": 1},
                    "avgQualPos": {"$avg": "$qual.qualPos"},
                    "avgGridPos": {"$avg": "$gridPositionNumber"},
                    "avgFinishPos": {"$avg": "$positionNumber"},
                    "avgPositionsGained": {"$avg": "$calcGained"},
                    "racesGained": {"$sum": {"$cond": [{"$gt": ["$calcGained", 0]}, 1, 0]}},
                    "racesLost": {"$sum": {"$cond": [{"$lt": ["$calcGained", 0]}, 1, 0]}},
                    "racesSame": {"$sum": {"$cond": [{"$eq": ["$calcGained", 0]}, 1, 0]}},
                }
            },
            {"$match": {"classifiedStarts": {"$gte": 50}}},
            {"$lookup": {"from": "drivers", "localField": "_id", "foreignField": "id", "as": "driver"}},
            {"$unwind": "$driver"},
            {
                "$project": {
                    "_id": 0,
                    "driverId": "$_id",
                    "driverName": "$driver.name",
                    "classifiedStarts": 1,
                    "avgQualPos": {"$round": ["$avgQualPos", 2]},
                    "avgGridPos": {"$round": ["$avgGridPos", 2]},
                    "avgFinishPos": {"$round": ["$avgFinishPos", 2]},
                    "avgPositionsGained": {"$round": ["$avgPositionsGained", 2]},
                    "racesGained": 1,
                    "racesLost": 1,
                    "racesSame": 1,
                }
            },
            {"$sort": {"avgPositionsGained": -1}},
        ],
    ),
    "BP3_Q2_constructor_conversion": (
        "race_results",
        [
            {"$match": {"positionNumber": {"$ne": None}, "gridPositionNumber": {"$ne": None}}},
            {
                "$lookup": {
                    "from": "qualifying_results",
                    "let": {"rId": "$raceId", "dId": "$driverId"},
                    "pipeline": [
                        {"$match": {"$expr": {"$and": [{"$eq": ["$raceId", "$$rId"]}, {"$eq": ["$driverId", "$$dId"]}]}}},
                        {"$project": {"_id": 0, "qualPos": "$positionNumber"}},
                    ],
                    "as": "qual",
                }
            },
            {"$unwind": {"path": "$qual", "preserveNullAndEmptyArrays": True}},
            {"$addFields": {"calcGained": {"$subtract": ["$gridPositionNumber", "$positionNumber"]}}},
            {
                "$group": {
                    "_id": "$constructorId",
                    "classifiedStarts": {"$sum": 1},
                    "avgQualPos": {"$avg": "$qual.qualPos"},
                    "avgGridPos": {"$avg": "$gridPositionNumber"},
                    "avgFinishPos": {"$avg": "$positionNumber"},
                    "avgPositionsGained": {"$avg": "$calcGained"},
                }
            },
            {"$lookup": {"from": "constructors", "localField": "_id", "foreignField": "id", "as": "constructor"}},
            {"$unwind": "$constructor"},
            {
                "$project": {
                    "_id": 0,
                    "constructorId": "$_id",
                    "constructorName": "$constructor.name",
                    "classifiedStarts": 1,
                    "avgQualPos": {"$round": ["$avgQualPos", 2]},
                    "avgGridPos": {"$round": ["$avgGridPos", 2]},
                    "avgFinishPos": {"$round": ["$avgFinishPos", 2]},
                    "avgPositionsGained": {"$round": ["$avgPositionsGained", 2]},
                }
            },
            {"$sort": {"avgPositionsGained": -1}},
        ],
    ),
    "BP3_Q3_grid_vs_finish_by_slot": (
        "race_results",
        [
            {"$match": {"gridPositionNumber": {"$gte": 1, "$lte": 20}}},
            {
                "$group": {
                    "_id": "$gridPositionNumber",
                    "startsFromSlot": {"$sum": 1},
                    "classifiedCount": {"$sum": {"$cond": [{"$ne": ["$positionNumber", None]}, 1, 0]}},
                    "wins": {"$sum": {"$cond": [{"$eq": ["$positionNumber", 1]}, 1, 0]}},
                    "podiums": {"$sum": {"$cond": [{"$and": [{"$ne": ["$positionNumber", None]}, {"$lte": ["$positionNumber", 3]}]}, 1, 0]}},
                    "avgFinishPos": {"$avg": "$positionNumber"},
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "gridPosition": "$_id",
                    "startsFromSlot": 1,
                    "classifiedCount": 1,
                    "winRatePct": {"$round": [{"$multiply": [{"$divide": ["$wins", "$startsFromSlot"]}, 100]}, 1]},
                    "podiumRatePct": {"$round": [{"$multiply": [{"$divide": ["$podiums", "$startsFromSlot"]}, 100]}, 1]},
                    "avgFinishPos": {"$round": ["$avgFinishPos", 2]},
                }
            },
            {"$sort": {"gridPosition": 1}},
        ],
    ),
    "BP3_Q4_top_recoveries_and_losses": (
        "race_results",
        [
            {"$match": {"positionNumber": {"$ne": None}, "gridPositionNumber": {"$ne": None}}},
            {"$addFields": {"calcGained": {"$subtract": ["$gridPositionNumber", "$positionNumber"]}}},
            {"$lookup": {"from": "drivers", "localField": "driverId", "foreignField": "id", "as": "driver"}},
            {"$unwind": "$driver"},
            {"$lookup": {"from": "races", "localField": "raceId", "foreignField": "id", "as": "race"}},
            {"$unwind": "$race"},
            {
                "$project": {
                    "_id": 0,
                    "year": 1,
                    "round": 1,
                    "raceName": "$race.officialName",
                    "driverName": "$driver.name",
                    "constructorId": 1,
                    "gridPositionNumber": 1,
                    "positionNumber": 1,
                    "positionsGained": "$calcGained",
                }
            },
            {"$sort": {"positionsGained": -1}},
            {"$limit": 10},
        ],
    ),

    # ---------------- BP4: PIT-STOP OPERATIONAL EFFICIENCY ----------------
    "BP4_Q1_constructor_pit_primary_le60s": (
        "pit_stops",
        [
            {"$match": {"timeMillis": {"$lte": 60000}}},
            {
                "$group": {
                    "_id": "$constructorId",
                    "stopCount": {"$sum": 1},
                    "medianMs": {"$median": {"input": "$timeMillis", "method": "approximate"}},
                    "meanMs": {"$avg": "$timeMillis"},
                    "minMs": {"$min": "$timeMillis"},
                    "maxMs": {"$max": "$timeMillis"},
                    "stdDevMs": {"$stdDevPop": "$timeMillis"},
                }
            },
            {"$lookup": {"from": "constructors", "localField": "_id", "foreignField": "id", "as": "constructor"}},
            {"$unwind": "$constructor"},
            {
                "$project": {
                    "_id": 0,
                    "constructorId": "$_id",
                    "constructorName": "$constructor.name",
                    "stopCount": 1,
                    "medianSec": {"$round": [{"$divide": ["$medianMs", 1000]}, 3]},
                    "meanSec": {"$round": [{"$divide": ["$meanMs", 1000]}, 3]},
                    "minSec": {"$round": [{"$divide": ["$minMs", 1000]}, 3]},
                    "maxSec": {"$round": [{"$divide": ["$maxMs", 1000]}, 3]},
                    "stdDevSec": {"$round": [{"$divide": ["$stdDevMs", 1000]}, 3]},
                }
            },
            {"$sort": {"medianSec": 1}},
        ],
    ),
    "BP4_Q2_constructor_pit_sensitivity_all": (
        "pit_stops",
        [
            {
                "$group": {
                    "_id": "$constructorId",
                    "totalStops": {"$sum": 1},
                    "gt60sCount": {"$sum": {"$cond": [{"$gt": ["$timeMillis", 60000]}, 1, 0]}},
                    "allMedianMs": {"$median": {"input": "$timeMillis", "method": "approximate"}},
                    "allMeanMs": {"$avg": "$timeMillis"},
                    "allMaxMs": {"$max": "$timeMillis"},
                }
            },
            {"$lookup": {"from": "constructors", "localField": "_id", "foreignField": "id", "as": "constructor"}},
            {"$unwind": "$constructor"},
            {
                "$project": {
                    "_id": 0,
                    "constructorId": "$_id",
                    "constructorName": "$constructor.name",
                    "totalStops": 1,
                    "gt60sCount": 1,
                    "gt60sPct": {"$round": [{"$multiply": [{"$divide": ["$gt60sCount", "$totalStops"]}, 100]}, 2]},
                    "allMedianSec": {"$round": [{"$divide": ["$allMedianMs", 1000]}, 3]},
                    "allMeanSec": {"$round": [{"$divide": ["$allMeanMs", 1000]}, 3]},
                    "allMaxSec": {"$round": [{"$divide": ["$allMaxMs", 1000]}, 3]},
                }
            },
            {"$sort": {"allMedianSec": 1}},
        ],
    ),
    "BP4_Q3_pit_season_trends": (
        "pit_stops",
        [
            {
                "$group": {
                    "_id": "$year",
                    "totalStops": {"$sum": 1},
                    "gt60sCount": {"$sum": {"$cond": [{"$gt": ["$timeMillis", 60000]}, 1, 0]}},
                    "allMedianMs": {"$median": {"input": "$timeMillis", "method": "approximate"}},
                    "allMeanMs": {"$avg": "$timeMillis"},
                    "le60sCount": {"$sum": {"$cond": [{"$lte": ["$timeMillis", 60000]}, 1, 0]}},
                    "le60sTimes": {"$push": {"$cond": [{"$lte": ["$timeMillis", 60000]}, "$timeMillis", "$$REMOVE"]}},
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "year": "$_id",
                    "totalStops": 1,
                    "le60sCount": 1,
                    "gt60sCount": 1,
                    "gt60sPct": {"$round": [{"$multiply": [{"$divide": ["$gt60sCount", "$totalStops"]}, 100]}, 2]},
                    "primaryMedianSec": {"$round": [{"$divide": [{"$median": {"input": "$le60sTimes", "method": "approximate"}}, 1000]}, 3]},
                    "primaryMeanSec": {"$round": [{"$divide": [{"$avg": "$le60sTimes"}, 1000]}, 3]},
                    "allMedianSec": {"$round": [{"$divide": ["$allMedianMs", 1000]}, 3]},
                    "allMeanSec": {"$round": [{"$divide": ["$allMeanMs", 1000]}, 3]},
                }
            },
            {"$sort": {"year": 1}},
        ],
    ),
    "BP4_Q4_driver_pit_top_teams_le60s": (
        "pit_stops",
        [
            {"$match": {"timeMillis": {"$lte": 60000}, "constructorId": {"$in": ["red-bull", "mercedes", "ferrari", "mclaren"]}}},
            {
                "$group": {
                    "_id": {"constructorId": "$constructorId", "driverId": "$driverId"},
                    "stopCount": {"$sum": 1},
                    "medianMs": {"$median": {"input": "$timeMillis", "method": "approximate"}},
                    "meanMs": {"$avg": "$timeMillis"},
                    "stdDevMs": {"$stdDevPop": "$timeMillis"},
                }
            },
            {"$match": {"stopCount": {"$gte": 50}}},
            {"$lookup": {"from": "drivers", "localField": "_id.driverId", "foreignField": "id", "as": "driver"}},
            {"$unwind": "$driver"},
            {
                "$project": {
                    "_id": 0,
                    "constructorId": "$_id.constructorId",
                    "driverId": "$_id.driverId",
                    "driverName": "$driver.name",
                    "stopCount": 1,
                    "medianSec": {"$round": [{"$divide": ["$medianMs", 1000]}, 3]},
                    "meanSec": {"$round": [{"$divide": ["$meanMs", 1000]}, 3]},
                    "stdDevSec": {"$round": [{"$divide": ["$stdDevMs", 1000]}, 3]},
                }
            },
            {"$sort": {"constructorId": 1, "medianSec": 1}},
        ],
    ),
}


def main():
    summary = {}
    for qid, (coll, pipeline) in QUERIES.items():
        res = list(db[coll].aggregate(pipeline))
        out_path = os.path.join(OUT_DIR, f"{qid}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump({"query_id": qid, "collection": coll, "pipeline": pipeline, "result_count": len(res), "results": res}, f, indent=2)
        summary[qid] = {"collection": coll, "rows": len(res), "top_3": res[:3]}
        print(f"  {qid:40s} -> {len(res):3d} rows")

    with open(os.path.join(OUT_DIR, "all_queries_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print("All 16 Phase 3 MongoDB aggregation pipelines executed successfully.")


if __name__ == "__main__":
    main()
