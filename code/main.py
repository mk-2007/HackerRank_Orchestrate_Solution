"""Run the campaign agent from the command line or import run()."""
import argparse
import csv
import json
from pathlib import Path

from agent import batch_interpret, plan_case
from archive import Archive, read_csv
from intelligence import MediaInspector, Model

FIELDS = (
    "case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
    "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale",
)
ROOT = Path(__file__).resolve().parent.parent


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def run(dataset, requests_name, output, report_dir, require_model=False, model_cache=None,
        case_ids=(), text_batch_size=1, verify_media=False, offline=False):
    archive = Archive(dataset)
    model = Model(model_cache, offline=offline)
    if require_model and not model.name:
        raise ValueError("ORCHESTRATE_MODEL must be configured for a model-backed run")
    inspector = MediaInspector(archive)
    requests = read_csv(Path(dataset) / requests_name)
    if case_ids:
        wanted = set(case_ids)
        requests = [request for request in requests if request["case_id"] in wanted]
        if {request["case_id"] for request in requests} != wanted:
            raise ValueError("One or more requested case IDs are absent from the input CSV")
    plans, traces = [], []
    batch_answers = {}
    for index, request in enumerate(requests, 1):
        if model.name and len(requests) < 25:
            print(f"Planning {index}/{len(requests)} ({request['case_id']})...", flush=True)
        unresolved = model.usage["unresolved"]
        if model.name and text_batch_size > 1 and (index - 1) % text_batch_size == 0:
            group = requests[index - 1:index - 1 + text_batch_size]
            batch_answers = batch_interpret([archive.case(row) for row in group], model)
            if require_model and model.usage["unresolved"] != unresolved:
                raise RuntimeError(f"Text batch interrupted at {request['case_id']}: {model.last_failure}")
        plan, trace = plan_case(archive, inspector, model, request, batch_answers.get(request["case_id"]), verify_media)
        if require_model and model.usage["unresolved"] != unresolved:
            raise RuntimeError(f"Model interrupted at {request['case_id']}. "
                               f"Resume with the same --model-cache. Last failure: {model.last_failure}")
        plans.append(plan)
        traces.append(trace)
        if model.name and (len(requests) < 25 or index % 25 == 0):
            print(f"Processed {index}/{len(requests)} requests; "
                  f"new model calls: {model.usage['calls']}; "
                  f"reused responses: {model.reused['responses']}.", flush=True)
    if require_model and not model.cache:
        raise RuntimeError("No model responses were available for publication")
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
        "offline": offline, "usage": model.usage, "checkpoint_reuse": model.reused, "text_batch_size": text_batch_size,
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
    parser.add_argument("--model-cache", type=Path, default=ROOT / ".run" / "model-cache",
                        help="Directory for completed model responses across attempts")
    parser.add_argument("--case", action="append", default=[], help="Run one case ID; repeat to select several")
    parser.add_argument("--text-batch-size", type=int, choices=range(1, 9), default=1,
                        help="Interpret this many independent requests per text-model call")
    parser.add_argument("--verify-placement-media", action="store_true",
                        help="Require served visual evidence for explicit signed video conditions")
    parser.add_argument("--offline", action="store_true",
                        help="Reuse checkpoints, require text cache hits and leave uncached visual evidence unverified")
    args = parser.parse_args()
    run(args.dataset, args.requests, args.output, args.report_dir, args.require_model, args.model_cache,
        args.case, args.text_batch_size, args.verify_placement_media, args.offline)


if __name__ == "__main__":
    main()
