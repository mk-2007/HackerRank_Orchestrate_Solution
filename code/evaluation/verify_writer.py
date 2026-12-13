"""Verify a writer run by comparing every plan and sentence with its source CSV."""
import argparse
from collections import Counter
from pathlib import Path

from scorecard import read
from writer_pilot import sentences


def verify(source, output):
    baseline, candidate = read(source), read(output)
    if candidate.keys() != baseline.keys():
        raise ValueError("Candidate case IDs differ from the fallback")
    changed = 0
    for key, row in candidate.items():
        original = baseline[key]
        if row.keys() != original.keys():
            raise ValueError(f"{key}: fields differ")
        if Counter(sentences(row["rationale"])) != Counter(sentences(original["rationale"])):
            raise ValueError(f"{key}: rationale lost or changed a source sentence")
        actual = row["creative_recommendations_json"]
        expected = original["creative_recommendations_json"]
        if len(actual) != len(expected):
            raise ValueError(f"{key}: creative count differs")
        for edit, prior in zip(actual, expected):
            if Counter(sentences(edit["proposed_change"])) != Counter(sentences(prior["proposed_change"])):
                raise ValueError(f"{key}: creative wording lost or changed a source sentence")
            if {**edit, "proposed_change": prior["proposed_change"]} != prior:
                raise ValueError(f"{key}: creative metadata differs")
        for field in row.keys() - {"rationale", "creative_recommendations_json"}:
            if row[field] != original[field]:
                raise ValueError(f"{key}: {field} differs")
        changed += row != original
    print(f"Verified {len(candidate)} cases. {changed} have reordered text.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fallback", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    verify(args.fallback, args.candidate)
