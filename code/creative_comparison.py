"""Retrieve visual evidence for the delivered window of each recorded arm."""
import re


def requests_delivered_comparison(question):
    return bool(re.search(
        r"\b(?:compare|contrast)\b[^.!?]{0,100}"
        r"\b(?:both|two|each)\b[^.!?]{0,50}\b(?:delivered cuts|clips|renders|videos|stills|openings)\b",
        question, re.I,
    ))


def delivered_inputs(ad, segments, inspector):
    """Get sampled frames and their identities, excluding unserved video frames."""
    windows = [(row["segment_start_ms"], row["segment_end_ms"]) for row in segments]
    assets, images = inspector.inspect(ad, segments, decode=True)
    views = []
    for asset in assets:
        points = asset["frames"] or ([None] if "dimensions" in asset else [])
        views.extend({"asset": asset["asset"], "second": point, "ad_id": ad["ad_id"]} for point in points)
    eligible = [(view, image) for view, image in zip(views, images)
                if view["second"] is None or any(start <= view["second"] * 1000 < end for start, end in windows)]
    return eligible[:6]


def inspect_delivered_arms(deliveries, comparison_ids, inspector, observe):
    """Return evidence per arm delivery. Identical media can have distinct windows."""
    findings = []
    for record in deliveries:
        matches = [row for row in record["comparisons"] if row["comparison_id"] in comparison_ids]
        if not matches:
            continue
        ad = record["ad"]
        segments = sorted(record["segments"], key=lambda row: row["segment_start_ms"])
        windows = [(row["segment_start_ms"], row["segment_end_ms"]) for row in segments]
        eligible = delivered_inputs(ad, segments, inspector)
        observation = observe([view for view, _ in eligible], [image for _, image in eligible]) if eligible else None
        for row in matches:
            findings.append({"comparison_id": row["comparison_id"], "arm_id": row["arm_id"],
                             "delivery_id": record["delivery"]["delivery_id"], "ad_id": ad["ad_id"],
                             "windows_ms": windows, "observation": observation})
    return findings


def delivered_observation_text(finding):
    observation = finding["observation"]
    if not observation:
        return None
    source = observation["asset"]
    point = observation["second"]
    if point is not None:
        source += f" at {point:g}s"
    return f"{source}: {observation['detail']}"

def recorded_differences(arms):
    """Compare observable design fields. Missing values cannot identify a change."""
    if len(arms) != 2:
        return []
    fields = (
        ("ad", "ad_copy", "catalog copy"), ("ad", "cta", "call to action"),
        ("ad", "media_path", "asset file"), ("scope", "language", "audience language"),
        ("scope", "audience", "audience"), ("scope", "channel", "placement"),
        ("scope", "region", "region"), ("scope", "device", "device"),
    )
    left, right = arms.values()
    differences = []
    for section, field, label in fields:
        parts = [{r[section].get(field) for r in side} for side in (left, right)]
        if all(part and None not in part and "" not in part for part in parts) and parts[0] != parts[1]:
            differences.append(label)
    windows = [{(s["segment_start_ms"], s["segment_end_ms"]) for r in side for s in r["segments"]}
               for side in (left, right)]
    if all(windows) and windows[0] != windows[1]:
        differences.append("reported playback windows")
    return differences
