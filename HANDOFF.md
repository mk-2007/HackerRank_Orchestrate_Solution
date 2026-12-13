# Handoff for the coding agent (from a Claude web session, 13 Dec 2026)

Read this, then log the turn. Also log, honestly, that Claude (web) wrote the changes below from the
uploaded code.zip, output.csv and log.txt. Claude had no Gemini access: nothing here has run with a real model.

## Changes
- New `code/enhance.py`: tool investigation on 20 complex cases, batched model writer, fact checks,
  one repair, coverage review, fallback to the existing text.
- `code/main.py`: `--enhance`, `--investigate N`, `--no-review`.
- `code/evaluation/main.py`: each verdict now lists retrieval, reasoning and decision steps.
- New `code/tests/test_enhance.py`; README and ARCHITECTURE sections.
- Allocation, metric and vision code are untouched, so existing cached responses should still be reused.

## Verified without a model
- 5 unit tests pass; 37/37 sample allocations match.
- Full 500 with a scripted fake model: pipeline completed and evaluator passed 500/500. This tests
  plumbing only, not text quality.

## Fix before submitting (serious)
The `evaluation/scored_traces.jsonl` inside the uploaded code.zip did not match the uploaded output.csv
(rationale differed in 99 cases, metrics in all 500), and the evaluator failed all 500 against it.
The final output.csv, traces, evaluation.md and usage_report.md must come from ONE run, and code.zip must be
built after it. Verify by unpacking code.zip and running its evaluator against the root output.csv.

## Steps
1. Copy the files over the repo's code/ (commit and tag the current state first: `git tag fallback-v1`).
2. `py -m unittest discover -s code/tests` and `py code/check_samples.py`.
3. Keep ORCHESTRATE_STRUCTURED_ASKS unset (it would invalidate cached responses). Keep the same
   `--text-batch-size 8` and `.run/model-cache` as before. Set ORCHESTRATE_REQUESTS_PER_MINUTE under my limit.
4. Pilot 25 varied cases (repeat `--case`), separate output and report dir:
   `py code/main.py --require-model --text-batch-size 8 --enhance --investigate 3 --output .run/pilot.csv --report-dir .run/pilot --case ...`
   Expect roughly 25 requests plus any uncached ones. Include peer, test-price, pending and brief cases.
5. Read all 25 old/new texts. Report: written vs fallback, top rejection reasons (in traces under `writer`),
   false statements found by hand, requests used. If many good texts are rejected, fix the general check
   in enhance.py and add a test. If false statements get through, add a check or do not promote.
6. Full run only after my go: `py code/main.py --require-model --text-batch-size 8 --enhance`
   then `py code/evaluation/main.py --relevance`. Estimate 200 to 400 requests (worst case). Check my daily
   quota first. A stop on quota publishes nothing; rerun the same command after reset to resume from cache.
7. Promote only if clearly better. Otherwise restore fallback-v1 and regenerate its reports so they match.
8. Update README figures with measured results, commit, push to `solution`, rebuild and verify code.zip,
   then log.txt, agent-trace.zip and chat_transcript.zip (include the Claude web chat export).

## Known limits
- Checks catch unknown numbers and IDs, not a right number used wrongly. Manual sampling is required.
- Structured fields `varied` and `held_fixed` are unchanged.
- Allocation logic still contains phrase-specific rules (for example the "cup framing" and "Free Delivery"
  branches in agent.py, if present). Generalise only if every allocation stays the same; otherwise describe
  them honestly in the interview.
