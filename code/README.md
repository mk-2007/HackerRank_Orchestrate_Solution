# HackerRank Orchestrate campaign agent

## Setup and run

Use Python 3.11 or newer. From the checkout root in PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r code/requirements.txt
.\.venv\Scripts\python.exe code/main.py
.\.venv\Scripts\python.exe code/evaluation/main.py
```

If `py` or `python` opens the Microsoft Store shortcut, use the full path to
your installed Python executable for the first command. The remaining commands
call the virtual environment directly and work without activation.

The runner reads the kickoff inputs from `dataset/` and generates `output.csv` at the checkout root. It writes one JSONL trace per scored request and run metadata under `code/evaluation/`. The evaluator writes the per-case verdict and usage reports there. To use an extracted code ZIP, put its files in `code/` beside the original `dataset/` or use the explicit paths shown by `--help`.

## Gemini endpoint

Create a key in Google AI Studio at https://aistudio.google.com/apikey. In the PowerShell window that will run the agent, set the following variables. The prompt keeps the API key out of the command history.

```powershell
$env:ORCHESTRATE_MODEL = 'gemini-3.5-flash-lite'
$env:ORCHESTRATE_MODEL_PROVIDER = 'Google Gemini'
$env:ORCHESTRATE_MODEL_URL = 'https://generativelanguage.googleapis.com/v1beta/openai'
$env:ORCHESTRATE_MODEL_KEY = [System.Net.NetworkCredential]::new(
    '', (Read-Host 'Gemini API key' -AsSecureString)
).Password
python code/smoke_model.py
```

The smoke test runs one request with a local image and confirms the endpoint can return a JSON observation. Confirm text and vision access before running the samples. Check the provider's rate limits and pricing before the 500-case run. If applicable, set `ORCHESTRATE_INPUT_PER_MTOK` and `ORCHESTRATE_OUTPUT_PER_MTOK` to the prices in USD per million tokens for the selected tier. Run the agent and evaluator in the same shell so the evaluator has those rates. A run without a configured model is an evidence-only baseline. The usage report records successful and failed calls for the actual run.

Use the worked requests for the first model-backed run:

```powershell
New-Item -ItemType Directory -Force .run | Out-Null
python code/main.py --require-model --requests sample_marketing_requests.csv --output .run/model-sample.csv --report-dir .run/model-sample
python code/evaluation/main.py --requests sample_marketing_requests.csv --output .run/model-sample.csv --report-dir .run/model-sample
```

Use `python code/main.py --require-model` for the model-backed scored run after validating the sample.
For a request-rate-limited run, add `--text-batch-size 8` to group uncached
text interpretations. Each case retains its own evidence, allocation, trace, and
visual review. Existing individual checkpoints are reused first. The default
batch size is one. Use the same batch size when resuming a batched run.
If quota or a provider error interrupts the run, rerun the same command with the same
`--model-cache` directory (default `.run/model-cache`). Checkpoints store completed model
responses and their token counts. The usage report lists reused responses separately from new calls.
Set `ORCHESTRATE_REQUESTS_PER_MINUTE` to a value below your project's active request rate
limit when running against a constrained quota. The client paces new requests, honors
short provider retry delays, and pauses on an explicit daily quota error.

## Decision and evaluation

The evidence tools index the local SQLite archive and use each case's reporting cutoff. The decision engine combines eligible placements under budget and current caps. It enumerates explicit quoted alternatives and combinations if they have fixed projected outcomes. Unsettled or unsupported performance cannot qualify a historical placement for spend. Text interpretation and creative recommendations use the configured model when available. Videos are sampled from local files using timestamped report ranges. The model receives JPEG frames in asset order and source IDs it can cite.

Completed comparisons use deliveries assigned to each arm. The findings report arm spend, qualifying outcomes, the secondary numerator and denominator, and the recorded assignment and controls. Proposed tests hold the listed controls constant and use the originating request's objective and secondary limit as a switch rule. The evaluator checks evidence coverage, the emitted CSV against the traces, raw metric arithmetic, eligibility, caps, quote feasibility, budgets, citations, and comparison coverage. These checks do not estimate the challenge leaderboard score or independently validate every visual claim.

The evidence-only run is reproducible. Provider model updates and responses can vary even at temperature zero. The model adapter caches identical requests in memory for a run, and tracks calls, failures and token counts. Rerun the complete workflow after changing the model or decision logic. Preserve the scored traces and evaluator reports from the run that produced the submitted CSV.

## Worked example and edge checks

```powershell
python code/check_samples.py
```
## Reproduce the independent worked-sample audit

From the repository root, use the project Python interpreter in either shell. These commands read existing predictions and traces. The first refreshes the evaluation and usage reports in the supplied report directory.

```text
python code/evaluation/main.py --requests sample_marketing_requests.csv --expected-output dataset/sample_output.csv --output .run/phase2-final/output.csv --report-dir .run/phase2-final
python code/evaluation/mutations.py dataset sample_marketing_requests.csv .run/phase2-final/output.csv
python code/evaluation/scorecard.py .run/phase2-final/output.csv dataset/sample_output.csv
```

See EXPERIMENTS.md for measured coverage and known gaps.
Metric display uses half-even rounding to two decimals. The secondary metric includes the observed numerator and denominator whenever a usable rate exists.
The worked scorecard checks proposed test cost, available funds and affordability wherever the reference prices an experiment.
Creative observations may appear in evidence even when the client requests no edit. The worked scorecard separately measures recommendation presence and comparison status.
For supported single-count changes in a confirmed cohort, the rationale reports the revised fraction, percentage and threshold verdict.
Explicit percentage-point gap requests use the unrounded historical cohort rate before formatting.
The independent evaluator checks standard historical net value and two supported finance questions. Alternative contract accounting and general prose quality require separate review.

## Ask coverage and judge calibration

Run the worked sample offline from the project root with the existing Gemini checkpoints:

```text
python code/evaluation/replay.py .run/questions-review
python code/evaluation/main.py --requests sample_marketing_requests.csv --expected-output dataset/sample_output.csv --output .run/questions-review/output.csv --report-dir .run/questions-review
python code/evaluation/judge.py dataset/sample_marketing_requests.csv .run/questions-review/output.csv .run/ask-calibration --gold dataset/sample_output.csv
```

The last command prepares ten reproducible packets. Add --live in a credentialed environment to request ten separate model judgments before retries. Check every judgment against its packet before using aggregate scores. Successful judgments are cached. The independent judge uses the configured model endpoint and a separate rubric. It grades the entire plan, including structured fields. A model can omit an ask even when its JSON passes validation.

For a sample trial of expanded request interpretation set ORCHESTRATE_STRUCTURED_ASKS=1 (PowerShell: $env:ORCHESTRATE_STRUCTURED_ASKS='1'; Bash: export ORCHESTRATE_STRUCTURED_ASKS=1). Use a separate report directory. This changes the text prompt and needs fresh text responses. Exact request excerpts are required for interpreted operations. The original interpretation remains the default for cached runs. The trace retains the extracted asks and lists answers produced by the five supported calculation tools. Other operations can be answered elsewhere in the plan and need independent review.

## Recommendation relevance

Add --relevance to the evaluator to check that a creative recommendation cites its source, a proposed test varies one recommended element at a time, and an explicit request for a sentence produces a copy recommendation. With --expected-output, the evaluator also detects unsolicited and missing creative edits and experiments using the worked references. The checks cover identifiable failures in the output. Assess copy quality and whether the complete plan answers the brief during pilot review.


## Selected explanation run

The submitted run uses the fallback planner plus evidence-based booking explanations, grounded exclusions, cohort threshold distances, and a copy test anchored to the current opening and confirmed outcome. It uses the existing cached Gemini interpretation and visual observations. The model enhancement writer is outside this submission path.

The unit test passed, all 37 worked allocations matched, and 500 scored plans passed the relevance evaluator. The scored run reused 235 provider responses with zero new requests. Allocations, unused balances, decision metrics and evidence references match the previous submission exactly. The run's evaluation report, usage report, traces and metadata are included in evaluation/.

To reproduce with the supplied dataset and existing checkpoints, run from the extracted solution directory with the same Gemini settings and structured asks unset:

```text
python main.py --dataset <dataset-directory> --require-model --text-batch-size 8 --model-cache <checkpoint-directory> --output output.csv --report-dir reproduced
python evaluation/main.py --dataset <dataset-directory> --relevance --output output.csv --report-dir reproduced
```

The selected replay formats source openings on one line and places only the proposed variant text in the treatment arm. Verified all 500 output rows and traces contain no duplicated control wording in the treatment arm.

### Signed placement and offline replay

Body-copy language requirements use the actual delivered copy and the latest signed note visible at cutoff. Supported script checks detect an incompatible body, independently of the image, CTA and audience locale.

Add `--verify-placement-media` to require positive evidence from the served window for explicit signed video conditions. Use an isolated report directory during validation. The evaluator with `--relevance` checks funded video against the signed note and recorded delivery frames. Review the visual judgment before selecting that run.

Add `--offline` to replay prior model checkpoints without networking. Text checkpoints must match; uncached visual calls remain unverified and are counted in the usage report. The free-tier rate inputs used for the cached candidate were set to zero per million tokens.
