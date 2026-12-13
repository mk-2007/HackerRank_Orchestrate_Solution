# Are the Campaigns Working?

A marketing budget decision agent for **HackerRank Orchestrate, December 2026**. It recommends which ads and placements to fund across 30 campaigns, using each client’s objective, spending caps, and secondary metric limit. It leaves unsupported spend unallocated and records the evidence behind each recommendation.

![Animated campaign decision flow. Retrieve cutoff evidence, calculate metrics, allocate budget, explain the plan, and evaluate the CSV.](docs/campaign-flow.gif)

## Architecture

```mermaid
flowchart TD
    R["Requests, briefs, SQLite reports and local media"] --> A["Archive and cutoff selection"]
    A --> M["Confirmed outcome and guardrail metrics"]
    A --> T["Request interpretation and relevant creative observations"]
    M --> D["Constrained allocation"]
    T --> S1["Signed creative eligibility"]
    S1 --> D
    D --> P["Plan, citations and explanation"]
    A --> P
    T --> P
    P --> O["CSV and per-case traces"]
    O --> E["Evidence, arithmetic and relevance evaluation"]
    A --> E
```

Gemini helps interpret request wording and inspect relevant media. Python selects evidence at the cutoff, computes the metrics, and applies eligibility and budget constraints. The agent reconstructs completed comparison arms from the recorded deliveries. When a request calls for a future test, the plan identifies what changes, what stays fixed, and the decision rule. [Component responsibilities](code/ARCHITECTURE.md)

## Project layout

| Path | Role |
| --- | --- |
| [code/main.py](code/main.py) | Runs the agent and writes predictions and traces. |
| [code/archive.py](code/archive.py) | Retrieves campaign, placement and report evidence from the local archive. |
| [code/intelligence.py](code/intelligence.py) | Handles model calls, response caching, and media inspection. |
| [code/placement_media.py](code/placement_media.py), [creative_comparison.py](code/creative_comparison.py) | Verify signed creative requirements and bind observations to delivered assets and playback windows. |
| [code/decision.py](code/decision.py) | Calculates metrics, checks constraints, and allocates budget. |
| [code/agent.py](code/agent.py), [questions.py](code/questions.py), [explain.py](code/explain.py) | Assemble plans, answer requested calculations and explain evidence. |
| [code/evaluation/](code/evaluation/) | Audits plans, compares worked answers, and tests corrupted outputs. |
| [code/tests/](code/tests/) | Tests calculation boundaries. |
| [dataset/](dataset/) | Challenge requests, worked examples, campaign briefs, SQLite reports, and media. |

## Run and evaluate

Use Python 3.11 or newer. In PowerShell from the repository root:

```powershell
py -3.11 -m venv .venv
$python = '.\.venv\Scripts\python.exe'
& $python -m pip install -r code/requirements.txt
& $python -m unittest discover -s code/tests
& $python code/check_samples.py

$run = '.run/solution'
New-Item -ItemType Directory -Force $run | Out-Null
& $python code/main.py --output "$run/output.csv" --report-dir $run
& $python code/evaluation/main.py --relevance --output "$run/output.csv" --report-dir $run
```

For the model-backed path, configure Gemini using the solution README, then add `--require-model --text-batch-size 8` to the agent command. To replay the selected run, use the same checkpoint directory and model settings. [Gemini setup and reproduction commands](code/README.md)

## Evaluation

| Check | Result |
| --- | --- |
| Worked allocations and balances | 37/37 matched |
| Unit tests | 17 passed |
| Initial strict-media live run | 500/500 evaluator passes |
| Reviewed strict-media replay | 500/500 evaluator passes using 339 cached responses |
| Selected fallback package | Extracted evaluator passed 500/500 against its exact CSV |

For the strict-media path, add `--verify-placement-media`. Gemini inspects the actual still or frames inside a delivery's recorded playback window. A bounded second pass can inspect smaller text with crops from the same image. Python checks the delivery, source, timing, and numeric constraints. The evaluator also checks signed message language, budget, ranking-related arithmetic, and proposed test pricing. Manual creative review found errors that automated checks missed, including the distinction between two visually similar guide covers.


## How a campaign decision is made

### 1. Build the decision snapshot

The runner reads the client brief and joins it to candidate placements, ad deliveries, and outcome reports. Publication and settlement are checked separately against the request cutoff. A pending result remains unknown, while a confirmed zero remains a measured result. The latest signed terms available at that cutoff define which placements can be booked.

### 2. Check the creative that actually ran

The language of the delivered body copy is checked separately from the image, button, and audience locale. A recorded comparison arm points to a delivery ID and its playback window. Identical video paths can therefore support very different observations. The strict-media path uses only the served still or frames inside the recorded window. When small text is unclear, the agent can inspect overlapping crops from the same original still and retain the source asset and crop coordinates in the trace.

### 3. Compute metrics and allocate

Each plan uses the client's qualifying event and objective. The planner computes cost per qualifying outcome, completed outcome count, or net contribution as appropriate. It checks the secondary requirement using the observed rate, applies scope and variant caps, and respects signed indivisible booking terms. Funded amounts and the unallocated balance reconcile to the client budget.

### 4. Explain the decision and propose a useful next test

Completed comparisons report the recorded arms and their supported outcomes. When the CTA and playback window both change, the result compares the delivered ads as a whole. A causal claim about one change requires evidence that isolates it. Proposed tests name the control and treatment, the conditions held fixed, and the result that would justify switching. Where the client supplies prices, the evaluator checks the cost of both arms, applicable fees, and the balance after rollout.

## Examples from the scored data

| Request | What the evidence revealed | Decision |
| --- | --- | --- |
| **AT&T · cases 127 and 612** | The same video contains an early “Same phones. New plan.” cut and a later monthly price with a four-line qualifier. | The unpriced placement uses the early cut. The price-led placement uses the later cut. |
| **Flipkart · case 455** | The variants share the image and English CTA. The signed placement calls for Telugu body copy. | The planner allocates $120 to the Telugu variant. Its 7.81% delivery failure rate meets the 10% limit. |
| **Postman · case 241** | A crop of the delivered still makes the general-edition title readable. The alternate cover is labelled Financial Services. | The general-edition ad receives $140. The Financial Services variant stays excluded from that placement. |

## Evaluation scope and cost

| Verification | Observed result |
| --- | --- |
| Worked requests | 37/37 matched the worked allocations and balances |
| Unit suite | 17 tests passed |
| Signed-media live pilot | 13/13 passed after enforcing the exact CTA and still-image count |
| Final strict-media replay | 500/500 evaluator passes |
| Checkpoint use | 339 reused responses and zero fresh requests in that replay |
| Token accounting | 777,752 tokens, including reused responses |
| Paid-price equivalent | $0.272734 total and $0.000545 per scored request at the supplied rates |

A passing evaluator checks what can be reproduced from the records. Manual review checks whether the creative claims are actually supported. For example, a model initially accepted one suitable image inside a gallery for a placement that required exactly one image. The planner now checks the asset count directly. Two optional visual follow-ups were uncached in the final strict replay. Both excluded images were reviewed separately and neither received spend.

## Reproduce and review a run

After setup, use a separate report directory so the predictions, scores, traces and usage report remain paired. The commands below assume the model settings described in the solution guide are configured.

```powershell
$run = '.run/reviewed-scored'
New-Item -ItemType Directory -Force $run | Out-Null
$env:ORCHESTRATE_INPUT_PER_MTOK = '0.30'
$env:ORCHESTRATE_OUTPUT_PER_MTOK = '2.50'
& $python code/main.py --require-model --text-batch-size 8 --verify-placement-media --output "$run/output.csv" --report-dir $run
if ($LASTEXITCODE -eq 0) {
    & $python code/evaluation/main.py --relevance --output "$run/output.csv" --report-dir $run
}
```

Use a case filter for a pilot and retain its evidence for comparison. For a cache replay, keep the model configuration, batch size, and checkpoint directory from the original run and add the offline flag. Uncached visual evidence stays unverified. A missing text checkpoint stops the replay.

| Generated artifact | What to inspect |
| --- | --- |
| output.csv | Booking amounts, metric statuses, evidence, rationale, and proposed or analyzed comparisons |
| scored_traces.jsonl | The per-case evidence and decisions behind the CSV |
| scored_metadata.json | Case count, model identity, request counts, and cache reuse |
| evaluation.md | Per-case verdicts and reasons |
| usage_report.md | Fresh and reused token counts, rates, total cost and cost per request |

## Submission

Keep the prediction CSV, scored traces, evaluation report, and usage report from one run together. The development log and exported coding sessions belong in the separate transcript archive. [Challenge contract](problem_statement.md) · [Submission formats](SUBMISSION.md) · [Session export guide](agent_trace_instructions.md)
