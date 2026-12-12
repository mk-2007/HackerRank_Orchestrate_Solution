"""Run the campaign agent from the command line or import run()."""
import argparse
import csv
import json
from pathlib import Path

from agent import plan_case
from archive import Archive, read_csv
from intelligence import MediaInspector, Model

FIELDS = (
    "case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
    "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale",
)
ROOT = Path(__file__).resolve().parent.parent


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def run(dataset, requests_name, output, report_dir, require_model=False):
    archive = Archive(dataset)
    model = Model()
    if require_model and not model.name:
        raise ValueError("ORCHESTRATE_MODEL must be configured for a model-backed run")
    inspector = MediaInspector(archive)
    requests = read_csv(Path(dataset) / requests_name)
    plans, traces = [], []
    for request in requests:
        plan, trace = plan_case(archive, inspector, model, request)
        plans.append(plan)
        traces.append(trace)
        if require_model and not model.cache:
            raise RuntimeError(f"Model returned no valid response: {model.usage['errors']}")
    if require_model and (model.usage["calls"] == model.usage["failures"]
                          or model.usage["failures"] > model.usage["calls"] / 4):
        raise RuntimeError(f"Too many model failures to publish this run: {model.usage['errors']}")
    with output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        for plan in plans:
            writer.writerow({
                key: encode(value) if key.endswith("_json") else value
                for key, value in plan.items()
            })
    report_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "scored_traces.jsonl").write_text(
        "".join(encode(trace) + "\n" for trace in traces), encoding="utf-8", newline="\n")
    (report_dir / "scored_metadata.json").write_text(encode({
        "request_count": len(plans), "model": model.name, "provider": model.provider,
        "usage": model.usage,
    }) + "\n", encoding="utf-8", newline="\n")
    print(f"Generated {len(plans)} plans. Model requests: {model.usage['calls']}.")
    return plans


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=ROOT / "dataset")
    parser.add_argument("--requests", default="marketing_requests.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "output.csv")
    parser.add_argument("--report-dir", type=Path, default=Path(__file__).parent / "evaluation")
    parser.add_argument("--require-model", action="store_true",
                        help="Stop before publication if the configured model is unavailable")
    args = parser.parse_args()
    run(args.dataset, args.requests, args.output, args.report_dir, args.require_model)


if __name__ == "__main__":
    main()
