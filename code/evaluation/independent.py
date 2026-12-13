"""Independent budget, citation and metric checks against read-only source databases."""
import sqlite3
import re
from collections import defaultdict
from decimal import Decimal

from placement_language import body_copy_conflict


def audit_connection(dataset):
    db = sqlite3.connect(":memory:", uri=True)
    db.row_factory = sqlite3.Row
    for table in ("case_scopes", "delivery_report", "outcome_reports", "secondary_reports",
                  "ads", "ab_tests", "ad_limits", "video_segment_metrics"):
        db.execute(f"ATTACH DATABASE ? AS db_{table}",
                   ((dataset / f"{table}.sqlite").resolve().as_uri() + "?mode=ro",))
    return db


def audit(request, plan, db):
    errors = []
    key, cutoff = request["case_id"], request["as_of"]
    money = lambda v: Decimal(str(v))
    allocations = plan["allocations_json"]
    amounts = [money(a["allocation_usd"]) for a in allocations]
    balance = money(plan["unallocated_budget_usd"])
    if (any(not a.is_finite() or a <= 0 for a in amounts) or not balance.is_finite()
            or balance < 0 or sum(amounts) + balance != money(request["budget_usd"])):
        errors.append("Independent budget reconciliation failed")
    for allocation in allocations:
        pair = allocation["scope"]["scope_id"], allocation["ad_variant_id"]
        signed = db.execute("""
            SELECT l.reason, a.ad_copy FROM ad_limits l JOIN ads a USING(ad_id)
            WHERE l.scope_id=? AND l.ad_id=? AND l.reported_on<=?
                  AND (l.effective_on IS NULL OR l.effective_on<=?)
            ORDER BY coalesce(l.effective_on, '') DESC, l.reported_on DESC,
                     CAST(substr(l.limit_id,instr(l.limit_id,'_')+1) AS INTEGER) DESC
            LIMIT 1
        """, (*pair, cutoff, cutoff)).fetchone()
        if signed and body_copy_conflict(signed["reason"], signed["ad_copy"]):
            errors.append(f"Funded ad violates the signed body-copy requirement for {pair}")
    visible = {key}
    grouped = defaultdict(list)
    basis = """ FROM delivery_report d JOIN case_scopes s USING(scope_id)
                WHERE s.case_id=? AND d.delivery_date<=? """
    for delivery in db.execute("SELECT d.*" + basis, (key, cutoff)):
        scope, ad, did = (delivery[k] for k in ("scope_id", "ad_id", "delivery_id"))
        visible.update((scope, ad, did))
        reports = []
        for table, field, target in (("outcome_reports", "event", request["success_event"]),
                                     ("secondary_reports", "metric", request["secondary_metric"])):
            report = db.execute(f"""SELECT * FROM {table} WHERE delivery_id=? AND {field}=?
                AND reported_on<=? ORDER BY reported_on DESC,
                CAST(substr(report_id,instr(report_id,'_')+1) AS INTEGER) DESC LIMIT 1""",
                                (did, target, cutoff)).fetchone()
            if report:
                visible.add(report["report_id"])
            reports.append(report if report and (not report["settles_on"] or report["settles_on"] <= cutoff) else None)
        grouped[scope, ad].append((money(delivery["spend_usd"]), *reports))
    visible.update(r[0] for r in db.execute("SELECT report_id FROM outcome_reports WHERE event LIKE '%order_start%' "
                   "AND reported_on<=? AND (settles_on IS NULL OR settles_on<=?) AND delivery_id IN "
                   "(SELECT d.delivery_id" + basis + ")", (cutoff, cutoff, key, cutoff)))
    for table, field in (("video_segment_metrics", "segment_report_id"), ("ab_tests", "comparison_id")):
        visible.update(r[0] for r in db.execute(f"SELECT {field} FROM {table} WHERE reported_on<=? "
                       "AND delivery_id IN (SELECT d.delivery_id" + basis + ")", (cutoff, key, cutoff)))
    visible.update(r[0] for r in db.execute("SELECT limit_id FROM ad_limits WHERE reported_on<=? "
                   "AND (effective_on IS NULL OR effective_on<=?) AND (scope_id,ad_id) IN "
                   "(SELECT d.scope_id,d.ad_id" + basis + ")", (cutoff, cutoff, key, cutoff)))
    question = request["question"].lower()
    visible.update(row["ad_id"] for row in db.execute(
        "SELECT ad_id, brand FROM ads WHERE ad_source='peer' AND campaign_id=?", (request["campaign_id"],))
                   if "peer" in question or row["brand"] and row["brand"].lower() in question)
    if any(ref["source_id"] not in visible for ref in plan["evidence_refs_json"]):
        errors.append("Independent citation scope or cutoff failed")
    for metric in plan["decision_metrics_json"]:
        pair = metric["scope"]["scope_id"], metric["ad_variant_id"]
        rows = grouped.get(pair)
        if not rows:
            errors.append("Independent metric placement missing")
            continue
        expected = {}
        if all(o and o["count"] is not None for _, o, _ in rows):
            count = sum(o["count"] for _, o, _ in rows)
            if request["objective"] == "max_confirmed_outcomes":
                expected["primary"] = money(count)
            elif request["objective"] == "cost_per_outcome" and count:
                expected["primary"] = sum(s for s, _, _ in rows) / count
            elif (request["objective"] == "net_value" and request["outcome_value_usd"]
                  and not re.search(r"already reflect|per qualifying unit for|published and effective",
                                    request["question"], re.I)):
                unit = money(request["outcome_value_usd"]) - money(request["incentive_cost_usd"] or 0)
                spend = sum(s for s, _, _ in rows)
                if spend:
                    net = count * unit - spend
                    expected["primary"] = net
                    funded = any(a["scope"]["scope_id"] == pair[0] and a["ad_variant_id"] == pair[1]
                                 for a in allocations)
                    question = request["question"].lower()
                    if funded and "per dollar of observed ad spend" in question:
                        answer = f"${net / spend:.2f} net per dollar"
                        if not any(pair[0] in line and pair[1] in line and answer in line
                                   for line in plan["rationale"].split(". ")):
                            errors.append(f"Missing net contribution per dollar for {pair}")
                    if funded and "credited order were reversed" in question:
                        answer = f"to ${net - unit:.2f}"
                        if not any(pair[0] in line and pair[1] in line and answer in line
                                   for line in plan["rationale"].split(". ")):
                            errors.append(f"Missing one-order reversal impact for {pair}")
        if all(r and r["numerator"] is not None and r["denominator"] for _, _, r in rows):
            expected["secondary"] = money(100 * sum(r["numerator"] for _, _, r in rows)) / sum(
                r["denominator"] for _, _, r in rows)
        for field, value in expected.items():
            actual = metric[field]["value"]
            if actual is None or not money(actual).is_finite() or abs(money(actual) - value) > Decimal("0.005"):
                errors.append(f"Independent {field} arithmetic failed for {pair}")
    return errors
