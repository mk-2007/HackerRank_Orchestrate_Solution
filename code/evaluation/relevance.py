"""Check relevance of proposed edits and experiments independently of agent routing."""
import json
import re
from decimal import Decimal



PER_ARM = re.compile(
    r"\$([0-9][0-9,]*(?:\.\d+)?)\s*(?:of media\s+)?(?:for each arm|[-\s]*per[-\s]+arm)\b", re.I
)
FIXED_FEE = re.compile(
    r"\bone[- ]time\s+\$([0-9][0-9,]*(?:\.\d+)?)|"
    r"\$([0-9][0-9,]*(?:\.\d+)?)\s+(?:once|one[- ]time)\b", re.I
)


def explicit_test_price(question, proposed, balance):
    """Verify explicitly quoted two-arm media cost separately from planner logic."""
    rates = {Decimal(match.replace(",", "")) for match in PER_ARM.findall(question)}
    # Multiple quoted rates require identifying the selected slot first.
    if len(rates) != 1:
        return []
    fees = [Decimal((first or second).replace(",", "")) for first, second in FIXED_FEE.findall(question)]
    cost = 2 * rates.pop() + sum(fees)
    if not proposed:
        return ["Explicit per-arm price has no proposed test"]
    for comparison in proposed:
        estimate = comparison.get("estimated_cost_usd")
        available = comparison.get("available_for_test_usd")
        if estimate is None or available is None:
            continue
        if (Decimal(str(estimate)) == cost and Decimal(str(available)) == balance
                and comparison.get("fits_budget") is (cost <= balance)):
            return []
    return [f"Explicit test price must reconcile to {cost:.2f} USD and the available balance"]


def check_visual_citation(plan, trace):
    observation = trace.get("creative_observation")
    if not observation:
        return []
    point = observation["second"]
    location = observation["asset"]
    sources = {observation["ad_id"]}
    if point is not None:
        location += f" at {point:g}s"
        sources.update(
            segment["segment_report_id"]
            for row in trace["evidence"]
            if row["ad"]["ad_id"] == observation["ad_id"]
            for segment in row["segments"]
            if segment["segment_start_ms"] <= point * 1000 < segment["segment_end_ms"]
        )
    expected = f"{location}: {observation['detail']}"
    refs = {ref["source_id"]: ref["detail"] for ref in plan["evidence_refs_json"]}
    if any(expected in refs.get(source, "") for source in sources):
        return []
    for item in plan["creative_recommendations_json"]:
        source = item.get("source_id")
        if source in sources and source in refs and expected in item["reference"]:
            return []
    return ["Visual claim must cite the observed ad or matching segment at the actual frame time"]

def check_relevance(question, plan, worked=None):
    issues = []
    creative = plan["creative_recommendations_json"]
    proposed = [c for c in plan["comparisons_json"] if c["status"] == "proposed"]
    if worked:
        expected_creative = json.loads(worked["creative_recommendations_json"])
        expected_proposed = [c for c in json.loads(worked["comparisons_json"]) if c["status"] == "proposed"]
        for label, actual, expected in (("creative edit", creative, expected_creative),
                                        ("proposed experiment", proposed, expected_proposed)):
            if bool(actual) != bool(expected):
                direction = "Unsolicited" if actual else "Missing"
                issues.append(f"{direction} {label} against worked answer")
    refs = {item["source_id"] for item in plan["evidence_refs_json"]}
    elements = {item["element"] for item in creative}
    for item in creative:
        if not item.get("source_id") or item["source_id"] not in refs:
            issues.append("Creative edit has no cited source")
        if not str(item.get("proposed_change") or "").strip():
            issues.append("Creative edit has no proposed change")
    if re.search(r"\b(?:testable sentence|sentence about|verification-message test)\b", question, re.I):
        if "copy" not in elements:
            issues.append("Requested sentence is missing a copy recommendation")
    for experiment in proposed:
        varied = experiment.get("varied", [])
        if len(varied) != 1 or (creative and varied[0] not in elements):
            issues.append("Experiment must isolate a single recommended creative change")
        fixed = experiment.get("held_fixed", [])
        if not isinstance(fixed, list) or len(set(fixed)) < 3:
            issues.append("Experiment lacks sufficient held-fixed controls")
    issues.extend(explicit_test_price(question, proposed, Decimal(str(plan["unallocated_budget_usd"]))))
    return issues
