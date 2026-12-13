"""Audit CSV plans against evidence and scored agent traces."""
import argparse
from collections import Counter, defaultdict
import csv
from decimal import Decimal
import json
import os
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation.relevance import check_relevance
from evaluation.independent import audit, audit_connection
from archive import Archive, read_csv
from decision import OPERATORS, placement_conflicts
from main import FIELDS, ROOT


def number(value):
    return Decimal(str(value))


def check_case(request, plan, trace, archive):
    issues = []
    context = archive.case(request)
    sources = {request["case_id"]}
    if context["peer_ad"]:
        sources.add(context["peer_ad"]["ad_id"])
    grouped = defaultdict(list)
    for record in context["deliveries"]:
        scope, ad = record["scope"]["scope_id"], record["ad"]
        grouped[(scope, ad["ad_id"])].append(record)
        sources.update((scope, ad["ad_id"], record["delivery"]["delivery_id"]))
        sources.update(row["report_id"] for row in (record["outcome"], record["secondary"]) if row)
        if "order_conversion" in trace.get("requested_calculations", {}):
            start = archive.order_start(record["delivery"]["delivery_id"], request["as_of"])
            if start:
                sources.add(start["report_id"])
        if record["limit"]:
            sources.add(record["limit"]["limit_id"])
        sources.update(row["comparison_id"] for row in record["comparisons"])
        sources.update(row["segment_report_id"] for row in record["segments"])

    def check(condition, issue):
        if not condition:
            issues.append(issue)

    check(bool(context["brief"]) and trace["brief_retrieved"], "Campaign brief missing")
    check(trace["as_of"] == request["as_of"] and trace["evidence"] == context["deliveries"],
          "Trace evidence differs from cutoff query")
    check(trace["plan"] == plan, "CSV and trace plans differ")
    refs = {item["source_id"] for item in plan["evidence_refs_json"]}
    check(refs <= sources and request["case_id"] in refs, "Citations include unavailable or unrelated IDs")
    metrics = {(item["scope"]["scope_id"], item["ad_variant_id"]): item
               for item in plan["decision_metrics_json"]}
    check(set(metrics) == set(grouped), "Decision metric coverage differs from delivered placements")
    confirmed_rates = {}
    for key, records in grouped.items():
        item = metrics.get(key)
        if not item:
            continue
        raw = [row["secondary"] for row in records]
        valid = [row for row in raw if row and row["numerator"] is not None and row["denominator"]]
        if len(valid) == len(raw):
            rate = number(sum(row["numerator"] for row in valid)) * 100 / sum(
                row["denominator"] for row in valid)
            confirmed_rates[key] = rate
            secondary = item["secondary"]
            expected = OPERATORS[request["secondary_operator"]](rate, number(request["secondary_limit_pct"]))
            check(secondary["meets_limit"] is expected and secondary["status"] == "confirmed"
                  and secondary["value"] is not None and abs(number(secondary["value"]) - rate) <= number("0.005"),
                  f"Secondary arithmetic or threshold mismatch for {key}")
        else:
            check(item["secondary"]["meets_limit"] is None, f"Unsettled secondary declared a pass or fail for {key}")
        outcome = [row["outcome"] for row in records]
        if all(row and row["count"] is not None for row in outcome):
            count = sum(row["count"] for row in outcome)
            spend = sum(number(row["delivery"]["spend_usd"]) for row in records)
            primary = item["primary"]
            if count and spend and request["objective"] == "cost_per_outcome":
                check(primary["value"] is not None and abs(number(primary["value"]) - spend / count) <= number("0.005"),
                      f"Cost per qualifying outcome mismatch for {key}")
            if request["objective"] == "max_confirmed_outcomes":
                check(primary["value"] == count, f"Confirmed outcome mismatch for {key}")
    by_scope = Counter()
    placed = set()
    budget = number(request["budget_usd"])
    quote = trace.get("quoted_booking")
    if quote is not None:
        projected = {(entry["scope_id"], entry["ad_id"]): entry for entry in quote}
        check(len(projected) == len(quote) == len(plan["allocations_json"]), "Quoted booking coverage mismatch")
        if quote:
            numerator = sum(entry["numerator"] for entry in quote)
            denominator = sum(entry["denominator"] for entry in quote)
            check(denominator > 0 and OPERATORS[request["secondary_operator"]](
                number(numerator) * 100 / denominator, number(request["secondary_limit_pct"])),
                "Quoted rollout breaches the combined secondary limit")
            local_cap = re.search(r"(\d+(?:\.\d+)?)% uninstall cap in every funded market",
                                  request["question"], re.I)
            if local_cap:
                by_market = defaultdict(lambda: [0, 0])
                for entry in quote:
                    by_market[entry["scope_id"]][0] += entry["numerator"]
                    by_market[entry["scope_id"]][1] += entry["denominator"]
                check(all(den > 0 and num * 100 <= number(local_cap[1]) * den
                          for num, den in by_market.values()), "Quoted rollout breaches a local secondary cap")
    for allocation in plan["allocations_json"]:
        key = allocation["scope"]["scope_id"], allocation["ad_variant_id"]
        amount = number(allocation["allocation_usd"])
        check(key not in placed and amount > 0, f"Nonpositive or duplicate allocation for {key}")
        placed.add(key)
        by_scope[key[0]] += amount
        if key not in grouped:
            issues.append(f"Unobserved allocation {key}")
            continue
        records = grouped[key]
        first = records[0]
        check(first["scope"]["eligible"] == 1 and first["ad"]["ad_source"] == "campaign"
              and first["ad"]["campaign_id"] == request["campaign_id"], f"Ineligible allocation for {key}")
        check(not placement_conflicts(records), f"Creative handoff violated for {key}")
        rate = confirmed_rates.get(key)
        if quote is None:
            check(rate is not None and OPERATORS[request["secondary_operator"]](
                rate, number(request["secondary_limit_pct"])), f"Unsupported secondary metric for {key}")
            check(all(row["outcome"] and row["outcome"]["count"] is not None for row in records),
                  f"Unsettled outcomes for funded {key}")
            if trace["terms"].get("fixed_booking"):
                check(bool(first["limit"]) and amount == number(first["limit"]["max_spend_usd"])
                      and len(plan["allocations_json"]) == 1, f"Indivisible block terms violated for {key}")
        else:
            match = projected.get(key)
            check(match is not None and amount == number(match["spend"]),
                  f"Quoted price mismatch for {key}")
        bound = first["limit"]
        if bound:
            cap, capacity = bound["max_spend_usd"], bound["remaining_capacity"]
            if cap is not None:
                check(amount <= number(cap), f"Exceeded current ad cap for {key}")
            if capacity is not None and all(row["outcome"] and row["outcome"]["count"] is not None for row in records):
                historic_spend = sum(number(row["delivery"]["spend_usd"]) for row in records)
                check(bool(historic_spend) and amount * sum(row["outcome"]["count"] for row in records)
                      <= capacity * historic_spend, f"Exceeded historical capacity estimate for {key}")
    for scope in context["scopes"]:
        cap = scope["max_spend_usd"]
        if cap is not None:
            check(by_scope[scope["scope_id"]] <= number(cap), f"Exceeded shared scope cap {scope['scope_id']}")
    remaining = number(plan["unallocated_budget_usd"])
    check(remaining >= 0 and sum(by_scope.values()) + remaining == budget, "Budget does not reconcile")
    tests = defaultdict(lambda: defaultdict(dict))
    for record in context["deliveries"]:
        for row in record["comparisons"]:
            tests[row["comparison_id"]][row["arm_id"]][row["delivery_id"]] = record
    analyzed = set()
    for comparison in plan["comparisons_json"]:
        if comparison["status"] == "analyzed":
            test = comparison["comparison_id"]
            analyzed.add(test)
            arms = tests.get(test, {})
            check(len(arms) >= 2 and set(comparison["arms"]) == set(arms),
                  f"Incorrect reported arms for {test}")
            check(test in refs, f"Comparison {test} lacks its assignment citation")
            finding = comparison.get("finding", "")
            for arm, deliveries in arms.items():
                # Rebuild the arm totals from the trace's source records.
                records = list(deliveries.values())
                spend = sum(number(row["delivery"]["spend_usd"]) for row in records)
                outcome = [row["outcome"]["count"] for row in records
                           if row["outcome"] and row["outcome"]["count"] is not None]
                reported_count = sum(outcome) if outcome else None
                secondary = [row["secondary"] for row in records if row["secondary"] and
                             row["secondary"]["numerator"] is not None and row["secondary"]["denominator"]]
                numerator = sum(row["numerator"] for row in secondary)
                denominator = sum(row["denominator"] for row in secondary)
                line = re.search(rf"{re.escape(arm)} \(([^)]*)\): \$([\d.]+) spend, "
                                 rf"(\d+|None) qualifying outcomes, (.+?)"
                                 rf"{re.escape(request['secondary_metric'])} (.*?)% "
                                 r"\((\d+)/(\d+), ([^,]+), ([^)]+)\)", finding)
                if not line:
                    issues.append(f"Missing checkable arm figures for {test}/{arm}")
                    continue
                check(set(line[1].split(", ")) == deliveries.keys() and number(line[2]) == spend
                      and line[3] == str(reported_count) and (int(line[6]), int(line[7])) == (numerator, denominator),
                      f"Comparison arm evidence or totals mismatch for {test}/{arm}")
                if denominator:
                    exact = number(numerator) * 100 / denominator
                    check(abs(number(line[5]) - exact) <= number("0.005"),
                          f"Comparison secondary rate mismatch for {test}/{arm}")
        else:
            check(comparison["comparison_id"] is None and len(comparison["arms"]) == 2
                  and bool(comparison.get("decision_rule")), "Invalid proposed test")
            if "estimated_cost_usd" in comparison:
                check(comparison["fits_budget"] == (number(comparison["estimated_cost_usd"]) <= remaining),
                      "Proposed test budget check disagrees with plan")
    check(analyzed == {key for key, arms in tests.items() if len(arms) >= 2},
          "Missing available completed comparison")
    for creative in plan["creative_recommendations_json"]:
        ad = creative["ad_variant_id"]
        check(ad is None or ad in refs, "Creative recommendation has no cited variant")
        check(bool(creative["reference"]), "Creative recommendation lacks a reference")
    observation = trace.get("creative_observation")
    if observation:
        asset = next((item for item in trace["media"] if item["asset"] == observation["asset"]
                      and item.get("ad_variant_id") == observation["ad_id"]), None)
        point = observation["second"]
        check(bool(asset) and (point in asset["frames"] if point is not None else "dimensions" in asset),
              "Creative observation cites an asset or frame absent from the inspected inputs")
        check(any(observation["asset"] in ref["detail"] and observation["detail"] in ref["detail"]
                  for ref in plan["evidence_refs_json"]) or any(item.get("source_id") in refs and observation["asset"] in item["reference"]
                  and observation["detail"] in item["reference"]
                  for item in plan["creative_recommendations_json"]),
              "Creative observation is missing from citations and recommendations")
    return issues


def evaluate(dataset, requests_file, output, reports, expected_output=None, case_ids=(), relevance=False):
    requests = read_csv(dataset / requests_file)
    if case_ids:
        wanted = set(case_ids)
        requests = [request for request in requests if request["case_id"] in wanted]
        if {request["case_id"] for request in requests} != wanted:
            raise ValueError("One or more requested case IDs are absent from the input CSV")
    archive = Archive(dataset)
    audit_db = audit_connection(dataset)
    with output.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames) != FIELDS:
            raise ValueError("Wrong output header")
        plans = {}
        for row in reader:
            if row["case_id"] in plans:
                raise ValueError("Duplicate case ID")
            for key in FIELDS:
                if key.endswith("_json"):
                    row[key] = json.loads(row[key])
                    if not isinstance(row[key], list) or not all(isinstance(x, dict) for x in row[key]):
                        raise ValueError(f"{key} must be an array of objects")
            row["unallocated_budget_usd"] = float(row["unallocated_budget_usd"])
            plans[row["case_id"]] = row
    traces = {}
    for line in (reports / "scored_traces.jsonl").read_text(encoding="utf-8").splitlines():
        trace = json.loads(line)
        if trace["case_id"] in traces:
            raise ValueError("Duplicate trace")
        traces[trace["case_id"]] = trace
    if set(plans) != {r["case_id"] for r in requests} or set(traces) != set(plans):
        raise ValueError("Case coverage is inconsistent")
    expected = {}
    if expected_output:
        expected = {row["case_id"]: row for row in read_csv(expected_output)}
        if case_ids:
            expected = {key: row for key, row in expected.items() if key in wanted}
        if set(expected) != set(plans):
            raise ValueError("Worked answer case coverage is inconsistent")

    def allocation_map(allocations):
        return {(item["scope"]["scope_id"], item["ad_variant_id"]): number(item["allocation_usd"])
                for item in allocations}
    lines = ["# Scored run evaluation", "",
             "PASS indicates that the automated evidence and arithmetic checks passed. "
             "Qualitative creative accuracy and alternative plans require separate review.", "",
             "| Case | Verdict | Checks and findings |", "| --- | --- | --- |"]
    failures = 0
    for request in requests:
        key = request["case_id"]
        issues = check_case(request, plans[key], traces[key], archive)
        issues.extend(audit(request, plans[key], audit_db))
        if expected:
            worked = expected[key]
            if (allocation_map(plans[key]["allocations_json"]) != allocation_map(json.loads(worked["allocations_json"]))
                    or number(plans[key]["unallocated_budget_usd"]) != number(worked["unallocated_budget_usd"])):
                issues.append("Allocation or unallocated balance differs from the worked answer")
        if relevance:
            issues.extend(check_relevance(request["question"], plans[key], expected.get(key)))
        verdict = "FAIL" if issues else "PASS"
        failures += bool(issues)
        message = "; ".join(issues) if issues else (
            f"Cutoff evidence and citations checked. {len(plans[key]['allocations_json'])} funded placements, "
            f"{len(plans[key]['comparisons_json'])} comparisons, budget reconciled.")
        trace = traces[key]
        writer = trace.get("writer") or {}
        steps = (f" Retrieval: brief and {len(trace['evidence'])} delivery records, "
                 f"{len(plans[key]['evidence_refs_json'])} citations."
                 f" Reasoning: {len(trace.get('investigation') or [])} investigation steps, "
                 f"writer {writer.get('status', 'not run')}."
                 f" Decision: {len(plans[key]['allocations_json'])} allocations, "
                 f"${plans[key]['unallocated_budget_usd']:.2f} unallocated.")
        lines.append(f"| {key} | {verdict} | {(message.rstrip('.') + '.' + steps).replace('|', '/')} |")
    lines.extend(("", f"**{len(requests) - failures} passed, {failures} failed.**", ""))
    (reports / "evaluation.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    meta = json.loads((reports / "scored_metadata.json").read_text(encoding="utf-8"))
    usage = meta["usage"]
    reused = meta.get("checkpoint_reuse") or {}
    count = meta["request_count"]
    input_tokens = usage["input_tokens"] + reused.get("input_tokens", 0)
    output_tokens = usage["output_tokens"] + reused.get("output_tokens", 0)
    tokens = input_tokens + output_tokens
    input_rate, output_rate = os.getenv("ORCHESTRATE_INPUT_PER_MTOK"), os.getenv("ORCHESTRATE_OUTPUT_PER_MTOK")
    cost = (input_tokens * float(input_rate) + output_tokens * float(output_rate)) / 1e6 \
        if input_rate and output_rate else 0 if not meta["model"] else None
    (reports / "usage_report.md").write_text(
        "# Full-run usage\n\n"
        f"- Requests: {count}\n- Provider: {meta['provider'] if meta['model'] else 'None'}\n"
        f"- Model: {meta['model'] or 'None (evidence-only run)'}\n"
        f"- New model calls this invocation: {usage['calls']} ({usage['failures']} failed)\n"
        f"- Failure categories: {usage.get('errors') or 'None'}\n"
        f"- Reused checkpoint responses: {reused.get('responses', 0)}\n"
        f"- Tokens originally used by reused responses: {reused.get('input_tokens', 0)} input, "
        f"{reused.get('output_tokens', 0)} output\n"
        f"- Input tokens including reused responses: {input_tokens}\n"
        f"- Output tokens including reused responses: {output_tokens}\n"
        f"- Total tokens: {tokens}\n- Average tokens per request: {tokens / max(count, 1):.2f}\n"
        + (f"- Estimated cost including reused responses: ${cost:.6f}\n"
           f"- Estimated cost per request: ${cost / max(count, 1):.6f}\n"
           if cost is not None else "- Estimated cost: unavailable without both model token prices\n"),
        encoding="utf-8", newline="\n")
    print(f"{len(requests) - failures} passed, {failures} failed")
    audit_db.close()
    return failures


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=ROOT / "dataset")
    parser.add_argument("--requests", default="marketing_requests.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "output.csv")
    parser.add_argument("--report-dir", type=Path, default=Path(__file__).parent)
    parser.add_argument("--expected-output", type=Path, help="Compare allocations against worked answers")
    parser.add_argument("--case", action="append", default=[], help="Audit one case ID; repeat to select several")
    parser.add_argument("--relevance", action="store_true", help="Audit recommendation and experiment alignment")
    options = parser.parse_args()
    sys.exit(bool(evaluate(options.dataset, options.requests, options.output, options.report_dir,
                           options.expected_output, options.case, options.relevance)))
