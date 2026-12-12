"""Read-only access to the campaign archive."""
import csv
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

TABLE_KEYS = {
    "ads": ("ad_id",),
    "case_scopes": ("case_id",),
    "delivery_report": ("scope_id",),
    "outcome_reports": ("delivery_id", "event"),
    "secondary_reports": ("delivery_id", "metric"),
    "ad_limits": ("scope_id", "ad_id"),
    "ab_tests": ("delivery_id",),
    "video_segment_metrics": ("delivery_id",),
}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def latest(rows, cutoff, effective=False):
    available = [
        row for row in rows
        if row["reported_on"] <= cutoff
        and (not effective or not row["effective_on"] or row["effective_on"] <= cutoff)
    ]
    if not available:
        return None
    return max(available, key=lambda row: (
        row["effective_on"] or "" if effective else "",
        row["reported_on"],
        int((row.get("report_id") or row["limit_id"]).rsplit("_", 1)[1]),
    ))


class Archive:
    def __init__(self, directory):
        self.directory = Path(directory).resolve()
        self.tables = {}
        for name, keys in TABLE_KEYS.items():
            index = defaultdict(list)
            uri = (self.directory / f"{name}.sqlite").as_uri() + "?mode=ro"
            with sqlite3.connect(uri, uri=True) as connection:
                connection.row_factory = sqlite3.Row
                for record in connection.execute(f"SELECT * FROM {name}"):
                    row = dict(record)
                    index[tuple(row[key] for key in keys)].append(row)
            self.tables[name] = dict(index)
        self.start_events = sorted({event for _, event in self.tables["outcome_reports"]
                                    if "order_start" in event})
        self.briefs = {}
        for path in sorted((self.directory / "campaign_briefs").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            for part in text.split("`"):
                if part.startswith("campaign_") and part[9:].isdigit():
                    self.briefs[part] = text
                    break

    def rows(self, table, *key):
        return self.tables[table].get(key, ())

    def order_start(self, delivery_id, cutoff):
        rows = [latest(self.rows("outcome_reports", delivery_id, event), cutoff)
                for event in self.start_events]
        rows = [row for row in rows if row and row["stage"] == "funnel" and
                (not row["settles_on"] or row["settles_on"] <= cutoff)]
        return rows[0] if len(rows) == 1 else None

    def case(self, request):
        cutoff = request["as_of"]
        scopes = self.rows("case_scopes", request["case_id"])
        deliveries = []
        for scope in scopes:
            for row in self.rows("delivery_report", scope["scope_id"]):
                if row["delivery_date"] > cutoff:
                    continue
                delivery_id = row["delivery_id"]
                ads = self.rows("ads", row["ad_id"])
                if not ads:
                    continue
                outcome = latest(self.rows(
                    "outcome_reports", delivery_id, request["success_event"]
                ), cutoff)
                secondary = latest(self.rows(
                    "secondary_reports", delivery_id, request["secondary_metric"]
                ), cutoff)
                # Preserve pending metadata but do not expose unsettled counts to models.
                if outcome and outcome["settles_on"] and outcome["settles_on"] > cutoff:
                    outcome = {**outcome, "count": None}
                if secondary and secondary["settles_on"] and secondary["settles_on"] > cutoff:
                    secondary = {**secondary, "numerator": None}
                deliveries.append({
                    "delivery": row, "scope": scope, "ad": ads[0],
                    "outcome": outcome, "secondary": secondary,
                    "limit": latest(self.rows("ad_limits", scope["scope_id"], row["ad_id"]),
                                    cutoff, effective=True),
                    "comparisons": [
                        item for item in self.rows("ab_tests", delivery_id)
                        if item["reported_on"] <= cutoff
                    ],
                    "segments": [
                        item for item in self.rows("video_segment_metrics", delivery_id)
                        if item["reported_on"] <= cutoff
                    ],
                })
        peer_ad = None
        question = request["question"].lower()
        if re.search(r"\bpeer\b", question):
            peers = [row for rows in self.tables["ads"].values() for row in rows
                     if row["ad_source"] == "peer" and row["campaign_id"] == request["campaign_id"]]
            named = [ad for ad in peers if ad["brand"] and ad["brand"].lower() in question]
            related = {item["ad"]["ad_id"] for item in deliveries
                       if item["delivery"]["delivery_id"] in question}
            terms = set(re.findall(r"[a-z]{4,}", question))

            def relevance(ad):
                copy = set(re.findall(r"[a-z]{4,}", (ad["ad_copy"] or "").lower()))
                return ad["ad_id"] in related, len(terms & copy)

            peer_ad = max(named or peers, key=relevance, default=None)
        return {"request": request, "scopes": scopes, "deliveries": deliveries,
                "brief": self.briefs.get(request["campaign_id"], ""), "peer_ad": peer_ad}

    def media_paths(self, ad):
        for relative in (ad["media_path"] or "").splitlines():
            path = (self.directory / relative.strip()).resolve()
            if path.is_relative_to(self.directory / "media") and path.is_file():
                yield path
