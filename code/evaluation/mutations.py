"""Inject one fault at a time into a saved sample plan and check independent findings."""
import argparse
import csv
from copy import deepcopy
from pathlib import Path

from independent import audit, audit_connection
from scorecard import read


def verify(dataset, requests, predictions):
    db = audit_connection(dataset)
    plans = read(predictions)
    with (dataset / requests).open(encoding="utf-8-sig", newline="") as source:
        for request in csv.DictReader(source):
            plan = plans[request["case_id"]]
            metric = next((i for i, m in enumerate(plan["decision_metrics_json"])
                           if m["secondary"]["status"] == "confirmed"), None)
            future = db.execute("""SELECT r.report_id FROM (SELECT report_id,delivery_id,reported_on FROM outcome_reports UNION ALL SELECT report_id,delivery_id,reported_on FROM secondary_reports) r JOIN delivery_report d USING(delivery_id)
                JOIN case_scopes s USING(scope_id) WHERE s.case_id=? AND r.reported_on>? LIMIT 1""",
                                (request["case_id"], request["as_of"])).fetchone()
            if metric is not None and future:
                break
        else:
            raise ValueError("No sample has both a confirmed rate and a future report")
    if audit(request, plan, db):
        raise ValueError("Unmodified control failed")
    for fault in ("budget", "future citation", "unrelated citation", "secondary arithmetic"):
        changed = deepcopy(plan)
        if fault == "budget":
            changed["unallocated_budget_usd"] = float(changed["unallocated_budget_usd"]) + 1
        elif fault == "secondary arithmetic":
            changed["decision_metrics_json"][metric]["secondary"]["value"] += 3
        else:
            unrelated = db.execute("SELECT scope_id FROM case_scopes WHERE case_id<>? LIMIT 1",
                                   (request["case_id"],)).fetchone()
            changed["evidence_refs_json"][0]["source_id"] = (future if fault == "future citation" else unrelated)[0]
        issues = audit(request, changed, db)
        if len(issues) != 1 or fault.split()[-1] not in issues[0].lower():
            raise AssertionError((fault, issues))
        print(f"{fault}: {issues[0]}")
    db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("requests")
    parser.add_argument("predictions", type=Path)
    args = parser.parse_args()
    verify(args.dataset, args.requests, args.predictions)

