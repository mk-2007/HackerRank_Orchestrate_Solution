"""Metric computation and constrained budget decisions."""
from collections import defaultdict
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_EVEN
from itertools import combinations
import operator
import re

from placement_language import body_copy_conflict

ZERO = Decimal(0)
CENT = Decimal("0.01")
OPERATORS = {"<=": operator.le, ">=": operator.ge, "<": operator.lt, ">": operator.gt,
             "=": operator.eq, "==": operator.eq}


def decimal(value):
    return Decimal(str(value))


def cash(value):
    return decimal(value).quantize(CENT, rounding=ROUND_DOWN)


def limit_pass(request, value):
    if value is None:
        return None
    return OPERATORS[request["secondary_operator"]](value, decimal(request["secondary_limit_pct"]))


def metric(name, value, unit, status):
    return {"name": name, "value": float(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN))
            if value is not None else None, "unit": unit, "status": status}


def facts(records):
    outcomes = [record["outcome"] for record in records]
    secondary = [record["secondary"] for record in records]
    spent = sum((decimal(record["delivery"]["spend_usd"]) for record in records), ZERO)
    counts = [row["count"] for row in outcomes if row and row["count"] is not None]
    rates = [row for row in secondary if row and row["numerator"] is not None
             and row["denominator"] and row["denominator"] > 0]
    numerator = sum(row["numerator"] for row in rates)
    denominator = sum(row["denominator"] for row in rates)
    rate = decimal(numerator) * 100 / denominator if denominator else None

    def status(rows, usable, field):
        if len(rows) == len(usable):
            return "confirmed"
        if usable:
            return "partial_window"
        if any(row and row.get("settles_on") and row[field] is None for row in rows):
            return "pending"
        return "unavailable"

    return {
        "spend": spent, "count": sum(counts) if counts else None, "rate": rate,
        "numerator": numerator, "denominator": denominator,
        "outcome_status": status(outcomes, counts, "count"),
        "secondary_status": status(secondary, rates, "numerator"),
    }


def baseline_terms(request):
    question = request["question"]
    terms = {}
    minimum = re.search(r"at least (\d+) confirmed outcomes", question, re.I)
    if minimum:
        terms["minimum_outcomes"] = int(minimum[1])
    if re.search(r"complete block|no partial blocks|full-budget alternatives|fixed booking options",
                 question, re.I):
        terms["fixed_booking"] = True
    signed = re.search(r"published and effective on (\d{4}-\d{2}-\d{2})", question)
    if signed and signed[1] <= request["as_of"]:
        terms["values"] = {
            ad: amount for amount, ad in re.findall(
                r"\$([\d.]+)(?: per qualifying unit)? for (ad_\d+)", question, re.I
            )
        }
        terms["contribution_only"] = "already reflect" in question.lower()
    return terms


def primary_result(request, result, key, terms):
    count, spend = result["count"], result["spend"]
    objective = request["objective"]
    density = decimal(count) / spend if count is not None and spend else None
    status = result["outcome_status"]
    if objective == "cost_per_outcome":
        return metric(objective, spend / count if count and spend else None, "USD",
                      status if count and spend or status != "confirmed" else "unavailable"), density
    if objective == "max_confirmed_outcomes":
        return metric(objective, decimal(count) if count is not None else None,
                      "count", status), density
    values = terms.get("values") or {}
    value = values.get(key[1], request.get("outcome_value_usd"))
    if value in ("", None) or density is None:
        return metric(objective, None, "USD", status if status != "confirmed" else "unavailable"), None
    contribution = decimal(value) - decimal(request.get("incentive_cost_usd") or 0)
    media_cost = ZERO if terms.get("contribution_only") else spend
    return metric(objective, contribution * count - media_cost, "USD", status), (
        contribution * density - (1 if media_cost else 0)
    )


def placement_conflicts(records):
    """Check explicit, mechanically verifiable requirements in current handoffs."""
    first = records[0]
    note = (first["limit"] or {}).get("reason") or ""
    conflict = body_copy_conflict(note, first["ad"].get("ad_copy"))
    if conflict:
        return [conflict]
    lower = note.lower()
    media = [path.strip() for path in (first["ad"]["media_path"] or "").splitlines() if path.strip()]
    image_count = re.search(r"\b(?:accepts|requires|allows) exactly (one|two|three|[0-9]+) (?:still )?images?\b",
                            note, re.I)
    if image_count:
        text = image_count[1].lower()
        expected = {"one": 1, "two": 2, "three": 3}.get(text)
        if expected is None:
            expected = int(text)
        count = sum(path.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".gif")) for path in media)
        if count != expected or len(media) != expected:
            return [f"The signed handoff requires exactly {expected} images. The delivered unit has {count} images."]
    action = re.search(
        r"\b(?:destination|CTA|button) requires\s+([“\"]?)(?P<label>[A-Z][^.!?;“”\"]{1,30})[”\"]?(?=[.!?;]|$)",
        note,
    )
    if action:
        label = action["label"].strip()
        delivered = first["ad"].get("cta") or ""
        if delivered.strip().casefold() != label.casefold():
            return [f'The signed handoff requires the button "{label}". The delivered button is "{delivered}".']
    has_video = any(path.lower().endswith(".mp4") for path in media)
    if ("caption-only placement" in lower or "no attached image or video" in lower) and media:
        return ["The current handoff clears caption-only delivery."]
    if ("in the video itself" in lower or "mobile video clearance" in lower) and not has_video:
        return ["The current handoff requires a video attachment."]
    duration = re.search(r"maximum (\d+(?:\.\d+)?)[ -]second video slot", lower)
    if duration:
        for record in records:
            segments = record["segments"]
            if not segments:
                continue
            played_ms = (max(row["segment_end_ms"] for row in segments) -
                         min(row["segment_start_ms"] for row in segments))
            if played_ms > decimal(duration[1]) * 1000:
                return [f"The reported {played_ms / 1000:g}s playback exceeds the {duration[1]}s slot."]
    return []


def candidates(context, terms):
    request = context["request"]
    grouped = defaultdict(list)
    for item in context["deliveries"]:
        key = item["scope"]["scope_id"], item["ad"]["ad_id"]
        grouped[key].append(item)
    result = []
    for key, records in grouped.items():
        item = records[0]
        computed = facts(records)
        primary, rank = primary_result(request, computed, key, terms)
        rate = computed["rate"]
        meets = limit_pass(request, rate) if computed["secondary_status"] == "confirmed" else None
        secondary = metric(request["secondary_metric"], rate, "percent", computed["secondary_status"])
        secondary.update(operator=request["secondary_operator"],
                         limit=float(request["secondary_limit_pct"]), meets_limit=meets)
        if computed["denominator"]:
            secondary.update(numerator=computed["numerator"], denominator=computed["denominator"])
        budget = cash(request["budget_usd"])
        scope_cap = item["scope"]["max_spend_usd"]
        scope_cap = cash(scope_cap) if scope_cap is not None else budget
        limit = item["limit"] or {}
        cap = limit.get("max_spend_usd")
        booking_price = cash(cap) if cap is not None else None
        cap = min(scope_cap, booking_price) if booking_price is not None else scope_cap
        capacity = limit.get("remaining_capacity")
        if capacity is not None:
            if capacity <= 0:
                cap = ZERO
            elif computed["count"] and computed["spend"]:
                cap = min(cap, cash(decimal(capacity) * computed["spend"] / computed["count"]))
        client = item["ad"]["ad_source"] == "campaign" and item["ad"]["campaign_id"] == request["campaign_id"]
        conflicts = placement_conflicts(records)
        eligible = client and item["scope"]["eligible"] == 1 and cap > 0 and not conflicts
        result.append({
            "key": key, "records": records, "facts": computed, "rank": rank,
            "eligible": eligible, "cap": cap, "scope_cap": scope_cap,
            "booking_price": booking_price, "client": client, "conflicts": conflicts,
            "metric": {"ad_variant_id": key[1], "scope": {"scope_id": key[0]},
                       "primary": primary, "secondary": secondary},
        })
    return result


def projected_booking(request, item, amount, terms):
    data = item["facts"]
    projected = int(amount * data["count"] / data["spend"])
    if request["objective"] != "net_value":
        return decimal(projected)
    value = (terms.get("values") or {}).get(item["key"][1], request.get("outcome_value_usd"))
    contribution = decimal(value) - decimal(request.get("incentive_cost_usd") or 0)
    return contribution * projected - (ZERO if terms.get("contribution_only") else amount)


def quoted_rollout(context, options):
    """Return the best nonoverlapping combination of explicitly priced options."""
    request = context["request"]
    question = request["question"]
    if "fixed booking options" not in question.lower():
        return None
    placements = {(item["records"][0]["scope"]["region"].casefold(), item["key"][1]): item
                  for item in options if item["eligible"]}
    offers = []
    for match in re.finditer(
        r"spend \$([\d.]+) on (ad_\d+) in ([^:.]+?) for (\d+) qualifying orders "
        r"from (\d+) installs with (\d+) expected uninstalls?", question, re.I,
    ):
        price, ad, region, outcomes, denominator, numerator = match.groups()
        item = placements.get((region.casefold().strip(), ad))
        if item:
            offers.append([(item, cash(price), int(outcomes), int(numerator), int(denominator))])
    bundle = re.search(
        r"bundle: (.+?)\. The bundle projects (.+?)\.", question, re.I
    )
    if bundle:
        entries = re.findall(
            r"\$([\d.]+) on ([A-Za-z ]+?) (ad_\d+) for (\d+)(?: qualifying orders)?",
            bundle[1], re.I,
        )
        rates = {region.casefold().strip(): (int(num), int(den)) for num, den, region in
                 re.findall(r"(\d+)(?: uninstalls?)? from (\d+) ([A-Za-z ]+?) installs", bundle[2], re.I)}
        together = []
        for price, region, ad, outcomes in entries:
            region = region.casefold().strip()
            if (region, ad) in placements and region in rates:
                together.append((placements[(region, ad)], cash(price), int(outcomes), *rates[region]))
        if len(together) == len(entries) and together:
            offers.append(together)
    market_limit = re.search(r"(\d+(?:\.\d+)?)% uninstall cap in every funded market", question, re.I)
    feasible = []
    for size in range(1, len(offers) + 1):
        for group in combinations(offers, size):
            entries = [entry for offer in group for entry in offer]
            keys = {entry[0]["key"] for entry in entries}
            spend = sum(entry[1] for entry in entries)
            if len(keys) != len(entries) or spend > cash(request["budget_usd"]):
                continue
            if any(price > item["cap"] or den <= 0 for item, price, _, _, den in entries):
                continue
            by_scope = defaultdict(lambda: [ZERO, 0, 0])
            for item, price, _, num, den in entries:
                totals = by_scope[item["key"][0]]
                totals[0] += price
                totals[1] += num
                totals[2] += den
            if any(by_scope[item["key"][0]][0] > item["scope_cap"] for item, *_ in entries):
                continue
            if market_limit and any(decimal(num) * 100 > decimal(market_limit[1]) * den
                                    for _, num, den in by_scope.values()):
                continue
            rate = decimal(sum(entry[3] for entry in entries)) * 100 / sum(entry[4] for entry in entries)
            if limit_pass(request, rate):
                feasible.append((sum(entry[2] for entry in entries), -spend, entries, rate))
    if not feasible:
        return {"allocations": {}, "entries": [], "rate": None}
    _, _, entries, rate = max(feasible, key=lambda item: item[:2])
    return {
        "allocations": {item["key"]: price for item, price, *_ in entries},
        "entries": [{"scope_id": item["key"][0], "ad_id": item["key"][1], "spend": float(price),
                     "outcomes": outcomes, "numerator": num, "denominator": den}
                    for item, price, outcomes, num, den in entries],
        "rate": float(rate),
    }


def allocate(context, options, terms):
    request = context["request"]
    budget = cash(request["budget_usd"])
    eligible = sorted((
        item for item in options
        if item["eligible"] and item["metric"]["secondary"]["meets_limit"] is True
        and item["facts"]["outcome_status"] == "confirmed"
        and item["facts"]["count"] >= terms.get("minimum_outcomes", 1)
        and item["rank"] is not None and item["rank"] > 0
    ), key=lambda item: (-item["rank"], item["key"]))
    if terms.get("fixed_booking"):
        priced = [
            (projected_booking(request, item, item["booking_price"], terms), item)
            for item in eligible
            if item["booking_price"] and item["booking_price"] <= min(budget, item["cap"])
        ]
        if priced:
            score, winner = max(priced, key=lambda pair: pair[0])
            if score > 0:
                return {winner["key"]: winner["booking_price"]}
        return {}
    spend = {}
    used_by_scope = defaultdict(lambda: ZERO)
    remaining = budget
    for item in eligible:
        scope, _ = item["key"]
        amount = min(remaining, item["cap"], item["scope_cap"] - used_by_scope[scope])
        if amount > 0:
            spend[item["key"]] = amount
            used_by_scope[scope] += amount
            remaining -= amount
        if not remaining:
            break
    return spend
