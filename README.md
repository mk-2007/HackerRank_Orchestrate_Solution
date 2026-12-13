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
    T --> D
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

## Verified results

| Check | Result |
| --- | --- |
| Worked allocations and balances | 37/37 matched the worked answers |
| Scored relevance evaluation | 500/500 passed |
| Extracted submission archive | 500/500 passed against the matching CSV |
| Selected scored replay | 235 cached model responses, zero new provider calls |

The evaluator checks the CSV contract, case coverage, cutoff evidence, budget reconciliation, relevant metric arithmetic, and proposal consistency. Qualitative review is still needed to assess whether the prose addresses every client question.

## Submission files

The submission consists of `code.zip`, the matching `output.csv`, and `chat_transcript.zip`. Package the scored traces and reports from the same run as the submitted predictions. Keep local working notes, model checkpoints, and generated artifacts outside version control. [Challenge contract](problem_statement.md) · [Packaging and submission](SUBMISSION.md) · [Coding-agent trace export](agent_trace_instructions.md)

## Creative quality and next release

The latest audit added independent checks for explicit two-arm prices and for tying a visual claim to the observed ad and exact frame time. The verified 500-case output passed both checks. The model comparison found identical bookings with and without Gemini, while visual evidence and creative recommendations changed. The next release gate is a focused comparison of what each path contributes to client-facing creative decisions. [Requirements, edge cases, and release gates](docs/creative-release-plan.md)

## Current creative candidate

The signed-language regression corrected one booking on the 500 scored requests. The previous predictions fail the new independent audit on that placement. A separate offline candidate passes all 500 checks and has a verified ZIP. Four uncached visual observations remain unverified. The opt-in signed-video eligibility gate is pending live visual validation. [Development and release gates](docs/creative-release-plan.md)
