"""Compare saved worked predictions to the reference, independent of generation."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = {}
        for row in csv.DictReader(source):
            key = row["case_id"]
            if key in rows:
                raise ValueError(f"Duplicate case {key}")
            rows[key] = {k: json.loads(v) if k.endswith("_json") else v for k, v in row.items()}
    return rows


def placements(items):
    return {(i["scope"]["scope_id"], i["ad_variant_id"]): i for i in items}


def compare(actual, gold):
    if actual.keys() != gold.keys():
        raise ValueError("Case coverage differs")
    counts = Counter()
    for key, row in actual.items():
        ref = gold[key]
        counts["allocation and balance matches"] += (
            placements(row["allocations_json"]) == placements(ref["allocations_json"])
            and float(row["unallocated_budget_usd"]) == float(ref["unallocated_budget_usd"]))
        metrics = placements(row["decision_metrics_json"])
        for pair, expected in placements(ref["decision_metrics_json"]).items():
            for field in ("primary", "secondary"):
                counts[field + " reference metrics"] += 1
                got = metrics.get(pair, {}).get(field, {})
                counts[field + " matching metrics"] += all(
                    k in got and (abs(got[k] - v) <= 0.005 if k == "value" and
                    isinstance(v, (float, int)) and isinstance(got[k], (float, int)) else got[k] == v)
                    for k, v in expected[field].items())
        a,b = ({i["source_id"] for i in x["evidence_refs_json"]} for x in (row, ref))
        counts["cited IDs"] += len(a)
        counts["reference IDs"] += len(b)
        counts["overlapping IDs"] += len(a & b)
        for proposal in ref["comparisons_json"]:
            if "estimated_cost_usd" in proposal:
                counts["reference priced tests"] += 1
                fields = ("estimated_cost_usd", "available_for_test_usd", "fits_budget")
                counts["matching priced tests"] += any(
                    item.get("status") == "proposed" and all(
                        field in item and item[field] == proposal[field] for field in fields)
                    for item in row["comparisons_json"])
        counts["creative presence matches"] += bool(row["creative_recommendations_json"]) == bool(ref["creative_recommendations_json"])
        counts["comparison status sets match"] += ({i["status"] for i in row["comparisons_json"]} ==
                                                   {i["status"] for i in ref["comparisons_json"]})
    return {"cases": len(actual), **counts, "citation precision": counts["overlapping IDs"]/max(1,counts["cited IDs"]),
            "citation recall": counts["overlapping IDs"]/max(1,counts["reference IDs"]),
            "semantic ask coverage": "unmeasured"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("gold", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(read(args.output), read(args.gold)), indent=2))
