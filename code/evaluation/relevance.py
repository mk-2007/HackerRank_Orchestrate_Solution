"""Check relevance of proposed edits and experiments independently of agent routing."""
import json
import re
from decimal import Decimal

from placement_media import requires_served_video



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


def check_delivered_creative(plan, trace):
    """Verify delivered-asset claims against the recorded arm and playback window."""
    entries = trace.get("delivered_creative")
    if entries is None:
        return []  # Prior traces predate per-arm inspection.
    comparisons = {c["comparison_id"]: c["finding"] for c in plan["comparisons_json"]
                   if c["status"] == "analyzed"}
    refs = {r["source_id"]: r["detail"] for r in plan["evidence_refs_json"]}
    expected = {
        (c["comparison_id"], c["arm_id"], row["delivery"]["delivery_id"]): row
        for row in trace["evidence"] for c in row["comparisons"]
        if c["comparison_id"] in comparisons
    }
    index = {(e["comparison_id"], e["arm_id"], e["delivery_id"]): e for e in entries}
    if index.keys() != expected.keys() or len(index) != len(entries):
        return ["Delivered creative evidence does not cover the recorded arm deliveries"]
    issues = []
    for key, row in expected.items():
        comparison, arm, delivery = key
        entry = index[key]
        observation = entry["observation"]
        if not observation:
            if f"{arm} ({delivery}) has no verified visual observation" not in comparisons[comparison]:
                issues.append(f"Missing visual limitation for {delivery}")
            continue
        catalog = row["ad"]
        asset = observation["asset"]
        paths = {path.strip().replace("\\", "/") for path in (catalog.get("media_path") or "").splitlines()}
        point = observation["second"]
        windows = [(r["segment_start_ms"], r["segment_end_ms"]) for r in row["segments"]]
        in_window = (point is None and not asset.lower().endswith(".mp4")
                     or point is not None and asset.lower().endswith(".mp4")
                     and any(start <= point * 1000 < end for start, end in windows))
        if observation["ad_id"] != catalog["ad_id"] or asset not in paths or not in_window:
            issues.append(f"Visual observation is outside the delivered asset or window for {delivery}")
            continue
        location = asset if point is None else f"{asset} at {point:g}s"
        quote = f"{location}: {observation['detail']}"
        if quote not in refs.get(delivery, "") or f"{arm} ({delivery}) showed {quote}" not in comparisons[comparison]:
            issues.append(f"Delivered creative claim lacks a matching citation for {delivery}")
    return issues



def check_placement_media(plan, trace):
    """Verify that every funded signed-video delivery has an in-window proof."""
    checks = trace.get("media_clearance")
    if checks is None:
        return []
    funded = {(item["scope"]["scope_id"], item["ad_variant_id"]) for item in plan["allocations_json"]}
    refs = {item["source_id"]: item["detail"] for item in plan["evidence_refs_json"]}
    indexed = {(item["scope_id"], item["ad_id"], item["delivery_id"]): item for item in checks}
    issues = []
    for row in trace["evidence"]:
        ad, delivery = row["ad"], row["delivery"]["delivery_id"]
        pair = row["scope"]["scope_id"], ad["ad_id"]
        note = row["limit"] or {}
        if pair not in funded or not requires_served_video(note.get("reason")):
            continue
        item = indexed.get((*pair, delivery), {})
        proof = item.get("proof") or {}
        frames = proof.get("frames") or []
        paths = {p.strip().replace("\\", "/") for p in (ad.get("media_path") or "").splitlines()}
        valid = frames and item.get("limit_id") == note["limit_id"] and all(
            frame.get("ad_id") == ad["ad_id"]
            and frame["asset"] in paths
            and ((frame["second"] is None and not frame["asset"].lower().endswith((".mp4", ".mov", ".webm"))
                  and frame["asset"] in refs.get(delivery, ""))
                 or (frame["second"] is not None
                     and any(segment["segment_start_ms"] <= frame["second"] * 1000 < segment["segment_end_ms"]
                             for segment in row["segments"])
                     and f"{frame['asset']} at {frame['second']:g}s" in refs.get(delivery, "")))
            for frame in frames
        )
        if not valid or not proof.get("detail") or proof["detail"] not in refs.get(delivery, ""):
            issues.append(f"Funded signed video has no cited in-window clearance for {delivery}")
    return issues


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
