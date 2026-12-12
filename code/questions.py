"""Resolve supported client questions against the same cutoff evidence as the booking."""
import re
from decimal import Decimal

# Each fallback recognizes a requested operation. A model can supply a paraphrase
# with an exact quote through the structured interpretation path.
PATTERNS = {
    "attendance_rate": r"attendance rates?",
    "combined_cohorts": r"combined historical .{0,80}count",
    "order_conversion": r"share of .{0,60}order starts",
    "incremental_capacity": r"still (?:have room|expand)|absorb (?:another|additional) dollar",
    "conditional_cost": r"if (?:that variant|its rate) cleared|if .{0,40}cleared the .*limit",
}


def requests_for(question, interpreted=()):
    asks = {}
    for kind, pattern in PATTERNS.items():
        match = re.search(pattern, question, re.I)
        if match:
            asks[kind] = match.group()
    for ask in interpreted:
        if isinstance(ask, dict) and ask.get("operation") in PATTERNS:
            quote = ask.get("quote")
            if isinstance(quote, str) and quote.strip() and quote in question:
                asks[ask["operation"]] = quote
    return asks


def answer(asks, request, options, allocations, cite, lookup_start):
    funded = [o for o in options if o["key"] in allocations]
    answers = {kind: [] for kind in asks}
    for kind in asks:
        lines = answers[kind]
        if kind == "combined_cohorts" and funded and all(
            o["facts"]["outcome_status"] == o["facts"]["secondary_status"] == "confirmed" for o in funded
        ):
            totals = [sum(o["facts"][field] for o in funded) for field in ("count", "numerator", "denominator")]
            count, num, den = totals
            lines.append(f"Across the funded placements, {count} qualifying outcomes were confirmed. "
                         f"The pooled {request['secondary_metric']} is {num}/{den} ({100*num/den:.2f}%).")
        for o in funded:
            scope, ad = o["key"]
            facts = o["facts"]
            region = o["records"][0]["scope"]["region"]
            label = f"{ad} in {region} ({scope})"
            if kind == "attendance_rate" and "no_show" in request["secondary_metric"] and facts["secondary_status"] == "confirmed":
                den = facts["denominator"]
                attended = den - facts["numerator"]
                lines.append(f"{label} had {attended}/{den} reviewed appointments attended ({100*attended/den:.2f}%).")
            if kind == "incremental_capacity" and o["booking_price"] is None:
                used = sum(amount for (where, _), amount in allocations.items() if where == scope)
                room = max(Decimal(0), min(o["cap"] - allocations[o["key"]], o["scope_cap"] - used))
                lines.append(f"{label} has ${room:.2f} of further room under the current caps.")
            if kind == "order_conversion" and facts["outcome_status"] == "confirmed":
                rows = [lookup_start(r["delivery"]["delivery_id"], request["as_of"]) for r in o["records"]]
                if rows and all(r and r["count"] is not None for r in rows):
                    den = sum(r["count"] for r in rows)
                    if den:
                        for r in rows:
                            cite(r["report_id"], f"{r['event']}: {r['count']} reported on {r['reported_on']}.")
                        lines.append(f"{label} delivered {facts['count']}/{den} observed starts ({100*facts['count']/den:.2f}%).")
            if kind == "conditional_cost" and request["objective"] == "cost_per_outcome":
                for other in options:
                    if other["key"][0] != scope or not other["eligible"] or other["facts"]["secondary_status"] != "pending":
                        continue
                    p, current = other["metric"]["primary"], o["metric"]["primary"]
                    if p["status"] == current["status"] == "confirmed" and None not in (p["value"], current["value"]):
                        result = "cheaper" if p["value"] < current["value"] else "equal in cost" if p["value"] == current["value"] else "more expensive"
                        lines.append(f"If its pending rate clears, {other['key'][1]} would be {result} at "
                                     f"${p['value']:.2f} versus ${current['value']:.2f} for {label}.")
    return answers
