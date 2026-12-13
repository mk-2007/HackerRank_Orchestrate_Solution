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

## Submission

Keep the prediction CSV, scored traces, evaluation report, and usage report from one run together. The development log and exported coding sessions belong in the separate transcript archive. [Challenge contract](problem_statement.md) · [Submission formats](SUBMISSION.md) · [Session export guide](agent_trace_instructions.md)
