"""Validate request interpretation before it can influence the plan."""
from questions import PATTERNS


SPEC_PROMPT = (
    " Enumerate every distinct requested deliverable in asks, an array of objects. "
    "Each object has quote (a verbatim substring of the client question), operation "
    "(attendance_rate, combined_cohorts, order_conversion, incremental_capacity, "
    "conditional_cost, allocation, comparison, creative, experiment, or other), and "
    "description (briefly describe what the client wants). Preserve region, scope, "
    "event, dates, exclusions and prices in the description when relevant. Include "
    "questions embedded in narrative instructions. Do not answer them."
)


def validated_asks(result, question):
    items = result.get("asks")
    if not isinstance(items, list):
        return []
    accepted = []
    seen = set()
    operations = set(PATTERNS) | {"allocation", "comparison", "creative", "experiment", "other"}
    for item in items:
        if not isinstance(item, dict):
            continue
        quote, operation, description = (item.get(k) for k in ("quote", "operation", "description"))
        if not all(isinstance(v, str) and v.strip() for v in (quote, operation, description)):
            continue
        if quote not in question or operation not in operations or (quote, operation) in seen:
            continue
        accepted.append(dict(quote=quote, operation=operation, description=description))
        seen.add((quote, operation))
    return accepted
