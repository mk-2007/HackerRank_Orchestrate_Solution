"""Exact, evidence-only explanations: why options were left out and what would flip the plan."""
from decimal import Decimal
import math
import re

from decision import limit_pass


def words(name):
    return name.replace("_", " ")


def flip_points(request, options, allocations):
    """How far each funded cohort is from breaking the client's limit."""
    lines = []
    operator = request["secondary_operator"]
    limit = Decimal(str(request["secondary_limit_pct"]))
    metric = words(request["secondary_metric"])
    for item in options:
        facts = item["facts"]
        if item["key"] not in allocations or facts["secondary_status"] != "confirmed" or not facts["denominator"]:
            continue
        scope, ad = item["key"]
        count, total = facts["numerator"], facts["denominator"]
        if not limit_pass(request, facts["rate"]):
            continue
        boundary = limit * total / 100
        if operator in ("<", "<="):
            highest = math.floor(boundary)
            if operator == "<" and highest == boundary:
                highest -= 1
            room, direction = min(highest, total) - count, "more"
        elif operator in (">", ">="):
            lowest = math.ceil(boundary)
            if operator == ">" and lowest == boundary:
                lowest += 1
            room, direction = count - max(lowest, 0), "fewer"
        else:
            continue
        if room < 0:
            continue
        change = f"one {direction} counted case would break it" if room == 0 else (
            f"it still passes with {room} {direction}, but not {room + 1}")
        lines.append(f"What would change this: {ad} in {scope} has {count}/{total} for {metric}; "
                     f"with the cohort unchanged, {change}.")
    return lines


def exclusions(request, options, allocations, limit_count=3):
    """State only reasons that the data settles; say nothing when the reason is unclear."""
    funded = [item for item in options if item["key"] in allocations]
    lines = []
    for item in options:
        if item["key"] in allocations or not item["client"] or item["conflicts"]:
            continue
        scope, ad = item["key"]
        facts, primary = item["facts"], item["metric"]["primary"]
        secondary = item["metric"]["secondary"]
        reason = None
        if not item["records"][0]["scope"]["eligible"]:
            reason = "the placement is not eligible"
        elif secondary["status"] == "confirmed" and not limit_pass(request, facts["rate"]):
            reason = (f"{facts['numerator']}/{facts['denominator']} ({facts['rate']:.2f}%) breaks the "
                      f"{request['secondary_operator']} {request['secondary_limit_pct']}% "
                      f"{words(request['secondary_metric'])} rule")
        elif secondary["status"] != "confirmed":
            reason = f"its {words(request['secondary_metric'])} result is not settled"
        elif primary["status"] != "confirmed" or primary["value"] is None:
            reason = "its primary result is not confirmed"
        elif funded and request["objective"] == "cost_per_outcome":
            best = max((f for f in funded if f["metric"]["primary"]["value"] is not None),
                       key=lambda f: f["metric"]["primary"]["value"], default=None)
            if best and primary["value"] > best["metric"]["primary"]["value"]:
                reason = (f"it passes the limit but costs ${primary['value']:.2f} per outcome, more than any "
                          "funded placement")
        if reason:
            lines.append(f"Not funded: {ad} in {scope}, because {reason}.")
    return lines[:limit_count]


def copy_edit(records, ad):
    """A concrete opening test built from the ad's own copy and the counted outcome."""
    report = next((item["outcome"] for item in records if item["outcome"]), None)
    if not report or not ad["ad_copy"]:
        return None
    action = (report["measurement_definition"] or "").strip().rstrip(".")
    if not action:
        action = " ".join(word for word in (report["event"] or "").split("_")
                          if word not in ("unique", "confirmed", "eligible", "settled", "qualified", "qualifying"))
    if not action:
        return None
    opening = re.split(r"(?<=[.!?…])\s+", ad["ad_copy"].strip())[0]
    opening = " ".join(opening.split())
    cta = f' Keep the CTA "{ad["cta"]}".' if ad["cta"] else ""
    return (f'Control keeps the current opening "{opening}" Variant: open with a direct invitation to the '
            f'counted action ({action}) before the current message. Use only approved offer terms.{cta}')
