"""Check worked allocation examples and high-impact decision boundaries."""
from copy import deepcopy
from decimal import Decimal
from tempfile import TemporaryDirectory
from pathlib import Path
import json

from archive import Archive, read_csv
from decision import candidates, limit_pass, quoted_rollout
from main import ROOT, run


def allocations(items):
    return {(item["ad_variant_id"], item["scope"]["scope_id"]): item["allocation_usd"]
            for item in items}


def main():
    dataset = ROOT / "dataset"
    archive = Archive(dataset)
    with TemporaryDirectory() as directory:
        temp = Path(directory)
        plans = run(dataset, "sample_marketing_requests.csv", temp / "sample.csv", temp)
    expected = {row["case_id"]: row for row in read_csv(dataset / "sample_output.csv")}
    for plan in plans:
        target = expected[plan["case_id"]]
        assert allocations(plan["allocations_json"]) == allocations(json.loads(target["allocations_json"])), plan["case_id"]
        assert plan["unallocated_budget_usd"] == float(target["unallocated_budget_usd"]), plan["case_id"]
    request = read_csv(dataset / "sample_marketing_requests.csv")[0]
    options = candidates(archive.case(request), {})
    assert any(o["metric"]["secondary"]["status"] == "pending" and
               o["metric"]["secondary"]["meets_limit"] is None for o in options)
    advanced = deepcopy(request)
    advanced["as_of"] = "2026-06-08"
    assert any(o["metric"]["secondary"]["value"] == 0 and
               o["metric"]["secondary"]["meets_limit"] is True
               for o in candidates(archive.case(advanced), {}))
    assert limit_pass(request, Decimal(request["secondary_limit_pct"]))
    floor = {**request, "secondary_operator": ">="}
    assert limit_pass(floor, Decimal(floor["secondary_limit_pct"]))
    assert not limit_pass(floor, Decimal(floor["secondary_limit_pct"]) - Decimal("0.01"))
    scenarios = {}
    for request in read_csv(dataset / "marketing_requests.csv"):
        if "fixed booking options" not in request["question"]:
            continue
        context = archive.case(request)
        quote = quoted_rollout(context, candidates(context, {}))
        label = "local" if "every funded market" in request["question"] else "aggregate"
        scenarios[label] = (sum(quote["allocations"].values()),
                            sum(entry["outcomes"] for entry in quote["entries"]))
    assert scenarios == {"aggregate": (Decimal(120), 20), "local": (Decimal(100), 17)}, scenarios
    print(f"{len(plans)} worked allocations matched. Cutoff, measured zero, threshold, and booking checks passed.")


if __name__ == "__main__":
    main()
