"""Check relevance of proposed edits and experiments independently of agent routing."""
import json
import re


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
    return issues
