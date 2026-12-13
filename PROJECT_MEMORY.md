# Project memory

The repository runs in four phases. For each phase, define the checks, run them in the terminal, inspect the output and traces, fix any mismatch, then run the checks again. Record evidence and the remaining work before advancing.

```mermaid
flowchart TD
    P1["1. Evidence and decision baseline: passed"] --> P2["2. Live model calibration: passed"]
    P2 --> P3["3. Scored run and independent audit: ready"]
    P3 --> P4["4. Reproduction and submission: pending"]
```

| Phase | Scope | Exit checks | State |
| --- | --- | --- | --- |
| 1. Evidence and decision baseline | Confirm the Python environment, read-only data tools, cutoff-aware metrics, caps, allocation, fixed bookings, CSV and evaluator. | Match the 37 worked allocations and remainders. Pass edge checks for pending versus zero, threshold boundaries and quoted bookings. Run the 500-case baseline, audit every row, and reproduce its bytes without changing kickoff data. | Passed. Results below. |
| 2. Live model calibration | Validate Gemini access, request interpretation, creative grounding, checkpoints and quota handling. Fix discrepancies against worked answers before approving the model path. | Pass the one-image smoke test and the 37-case allocation comparison. Review cases that request creative observations or tests against the actual assets. Explain any fallbacks and record the call and token budget for Phase 3. | Passed. Reviewed four live model observations against local media, then replayed all 37 worked cases using 41 genuine Gemini checkpoints. All worked allocations and balances matched. |
| 3. Scored run and independent audit | Confirm the model quota, generate the official 500-case CSV with traces, and review all cases with the evaluator. | Check exact coverage and schema, cited cutoff evidence, constraints, comparisons, and budget. Review qualitative findings by objective, creative requirement and failure mode, then rerun after fixes. Keep usage totals tied to the approved run. | Ready for the credentialed terminal. A 500-case routing dry run estimated 500 text calls and 51 visual calls before retries. |
| 4. Reproduction and submission | Freeze the approved run, reproduce from clean extraction, stage the code, output, reports and development transcript. | Verify the three upload artifacts and archive contents, preserve both scored and coding-session traces, check the live deadline, and obtain user approval for final submission. | Pending. Baseline archive reproduction was tested. Final artifacts and coding-session export are outstanding. |

## Phase 1 record

- Verified the Windows Python 3.11.9 virtual environment and media reader. Git main tracks solution/main.
- Passed the 37 worked cases, including Starbucks at $55 in Boston, $110 in Seattle, and $15 unallocated.
- Ran the 500-case baseline and evaluator in a fresh .run/phase1 directory. All 500 cases passed the automated checks. The generated CSV matched the earlier baseline byte for byte. SHA-256 is 02B463F347347457B1E8588D5CA551EA21B243CDDFF0637E3A83E98A4996669B.
- Verified the kickoff dataset has no changes. Automated checks cover mechanics and do not determine leaderboard score or visual correctness.
- No Phase 1 work remains.

## Phase 2 iteration record

1. The participant's Gemini 3.5 Flash-Lite smoke test described a real local image. The live sample completed after quota pacing and reused prior responses. Its original evaluator reported 37 PASS.
2. Compared it directly against sample_output.csv. The original run matched 36 of 37. In the Chicago pickup request Gemini inferred a fixed booking from the existence of a slot, withdrew the supported $73, and passed the previous structural evaluator. Required evidence for model-derived booking terms and added a worked-answer evaluator option. The evaluator now flags the original mismatch.
3. Replayed cached responses with network disabled. The repaired plan matches all 37 worked allocations and remainders. The corrected Chicago creative selection requires one fresh vision response for ad_06. The diagnostic used the evidence-only creative fallback for that one call.
4. Reviewed cached creative outputs. Some repeated budget recommendations, cited bare IDs as visual references, or named unrelated ads. Added filtering for those cases. One cached observation passed the stronger filter. Next, narrow the model prompt to concrete observations in selected assets, rerun a small group of creative-dependent worked cases, and compare cited frames or copy with the assets. Then run the complete live sample again.
5. Narrowed the model call to literal observations of numbered inputs from the selected or requested peer creative. The agent constructs asset and timestamp citations from the supplied frame index. It keeps pricing and performance claims out of the vision prompt. Tested cases 01, 32, 33 and 34 with real local image decoding and simulated model responses. All four matched worked allocations; one or two images were sent per call. A live four-case calibration is next, then the complete live worked sample. The Chicago allocation still needs confirmation in that complete run; its corrected review no longer requires a vision call because the question asks about fulfillment and budget.

## Operating notes

- The key is confined to the participant's PowerShell. Workspace commands can audit written files and replay checkpoints. Live requests require the credentialed shell.
- Keep .run/model-cache for successful provider responses. Never add the cache, generated CSV, virtual environment, or transcript to Git.
- GitHub's solution remote is configured. The workspace has repeatedly failed to resolve GitHub, while the participant's PowerShell has published successfully.

## Phase 2 closure and Phase 3 start

6. All four live observations matched the supplied assets. Verified the Starbucks order-ahead frame at 3.5s and selector at 5.9s, CHAGEE still, and Meesho first-order still. Corrected the CHAGEE test to hold flavor fixed and the Flipkart test to vary approved delivery wording.
7. Replayed the corrected pipeline with all 41 genuine Gemini responses cached and blocked network access. The complete worked sample passed 37/37 and required no new model responses. Outputs are under .run/phase2-final.
8. Simulated scored routing over all 500 inputs. Approximately 551 calls before retries, with 51 visual calls. Run the credentialed scored job into .run/phase3 first. Review the CSV, traces, and usage before promoting the scored file to the submission root.

## December 12 checkpoint and four-phase improvement plan

The original scored run finished with 500 plans. The saved baseline and its cache are the recovery point. The original evaluator reported 500 passes. The improvement cycle below starts from that baseline.

1. Independent evaluation is underway. The completed sample audit, mutation outcomes and field comparisons are in code/EXPERIMENTS.md. Next investigate the 14 metric differences, independent net-value checks, and question coverage.
2. Improve grounded request interpretation and writing on worked cases. Track exclusions, creative specificity and priced tests, then evaluate the changes against Phase 1.
3. After the quota reset and quality gate, review a scored pilot before authorizing a full regeneration. Keep the original scored predictions separately.
4. Validate the selected output and package, export genuine session traces and the transcript, then obtain upload approval.

Evidence flow for this checkpoint: source CSV and SQLite tables feed independent checks; saved predictions and worked answers feed the scorecard; the scorecard and corruption tests feed the experiment log. No new model calls or scored regeneration in this iteration.

## Sample metric reconciliation

Ten metric values differed by one cent or percentage-point hundredth at rounding ties. Using half-even rounding for display resolved them. Four secondary metrics lacked the observed numerator and denominator. Emitting the counts behind each usable rate resolved those differences. Network-blocked sample replay matched 270/270 primary and 270/270 secondary reference metrics, and 37/37 allocations and balances. No new provider calls. The scored submission still uses the baseline. Semantic ask coverage remains open.

## Priced experiment requests

Worked requests supplying a per-arm price now contribute that price to experiment feasibility. Reference agreement on cost, available balance and affordability improved from 0/2 to 2/2. Both experiments cost $50. The $60 balance leaves $10 headroom; the $30 balance affords $15 per arm and leaves a $20 shortfall. All 37 allocations and 540 reference metric entries still matched on network-blocked replay. Scored predictions were not regenerated. General semantic coverage remains unmeasured.

## Worked creative request routing

On 37 worked requests the agent previously produced 12 unsolicited creative recommendations and 10 extra comparison status sets. It now keeps inspected visual observations in evidence and looks for a request for an edit or experiment before recommending one. Requests for actual selected copy can quote the funded ads. Agreement on recommendation presence improved from 25/37 to 37/37 and comparison status sets from 27/37 to 37/37. Worked allocations, 540 reference metrics and both priced tests still matched. This is development-set routing agreement. The wording gate can miss paraphrases; creative quality and semantic ask coverage remain open.

## Fixed-cohort sensitivity

Three worked questions request a changed count in the same reviewed cohort. The planner now reports four funded-placement scenarios: 2/16 returns (12.50%), 46/50 verified (92.00%), and 2/21 substitutions in each of two cohorts (9.52%). All four breach their respective limits. Checked against the worked rationales. All 37 plans passed on offline replay, with zero new provider calls. Other hypothetical scenarios and paraphrases remain unverified.

## Threshold distances

Worked threshold-distance requests now show the count, denominator, exact-rate distance and threshold verdict. Reviewed two requests: the named regional volume leader was 12 points below its floor; the funded return cohorts had 4.12 and 4.44 points of room. Replayed all 37 worked plans with sockets blocked: 37 passed, no provider calls. This checks the observed phrasings only.

## Net-value audit and rationale review

Independent SQL now checks historical net value when the request provides a unit value under standard media-cost accounting. Two previously passing worked plans failed new rationale checks across four funded placements. Added observed contribution per dollar and ordering, and the one-order reversal impact. Offline replay restored 37/37 and all 540 reference metrics. Signed overrides and alternative accounting still need independent verification.

## Goal checkpoint: requested calculations and calibration

Goal: repair five rationale omissions and prepare semantic calibration. Implemented attendance complement, pooled outcomes and rates, order-start conversion, conditional cost and incremental capacity. Verified 26 qualifying outcomes with 2/28 failures, attendance 13/14 and 12/13, conversions 20/37 and 18/52, conditional cost $3.18 versus $3.45, and $7 remaining capacity. Seven worked requests exercised these tools. Full replay twice: 37/37, zero provider calls. Preserved 540 metric matches, both priced tests and all four evidence mutations. Added opt-in quote-validated interpretation and a separate judge with ten reproducible calibration packets. Offline simulated paraphrase and malformed-judgment checks passed. No live extraction, judge calibration or new scored run yet.

## Calibration recovery

Two live judge responses were cached. One gave null score and null reason for test quality on a worked allocation request with no proposed test. The validator now accepts that explicit pair when neither prediction nor worked reference proposes a test; other malformed nonempty responses get one bounded repair. Recovered and validated both reviews offline. Remaining eight reviews need the credentialed terminal.

Recovered the third live calibration review: numbered ask records in a JSON object now normalize to an array before full validation. Three cached reviews passed offline. Seven remain. A failed schema repair now leaves that case unresolved and allows the batch to finish other cases.

Nine calibration reviews completed. The tenth response contains a rationale explanation but no numeric grade. Added a single-dimension recovery and validated acceptance/rejection offline. The judge also overlooked the explicit $10 headroom in the submitted rationale; flag this for human calibration before interpreting scores.

## Calibration review and pilot preparation

Read all ten live judge reviews. Confirmed errors: case 636 explicitly states $10 headroom despite a partial verdict, and its recovery grade rejects identifiers present in the worked plan. Three allocation-only plans received test-quality scores. Case 11 was marked missing for wording that defines the success event. Judge scores are diagnostic pending calibration. Re-audited saved 500-case baseline: 500 passed. Fixed random seed 20261213 selected 25 scored requests in .run/pilot-cached/cases.txt. Cache-only replay hit a batch cache miss. Evidence-only dry run: 25 passed. Structured live pilot remains pending.

## Recommendation relevance and 14:00 PKT submission cutoff

The separate relevance check found three failures in the last worked run (34/37). The planner now cites the source of suggested edits and provides explicit copy for supported process-instruction requests. After repair, 37/37 passed with 540 matching metrics and both priced tests. Detected injected unsolicited edit, unsupported source and multi-variable experiment. Twenty-five scored pilot cases passed evidence-only with relevance enabled. Live structured pilot and genuine session export remain pending. The root baseline ZIP and CSV are the fallback for the 14:00 PKT cutoff.

Improved scored replay finished 500/500 with 235 cached responses and zero new calls. No allocations or balances changed. All 14 test prices now include applicable setup fees. Fixed case 275 brief and removed 21 None CTA occurrences. Verified staged package and reviewed 20 sampled rows. Root baseline preserved. See SCORED_CANDIDATE_REVIEW.md.

Verified case 275 uses general logic driven by requested asset type, matched peer brand, and cited catalog language. Promoted verified offline fallback at the root, preserving the original baseline. Commit c10f480 records hashes. Git push failed at credential helper. Added a separate grounded writer pilot that preserves complete verified sentences and stops at the second HTTP 429. Fixture run passed 25/25. Live blocked because the workspace process has no configured Gemini model or key. Writer requires five pilot requests and 100 requests for 500 cases before retries or cache hits.

Live writer pilot passed 25/25. Five Gemini calls, 4,950 input and 862 output tokens, zero failures. Exact sentence multiset validation passed for all 25. Four cases changed and the other 21 kept their original text. One malformed rationale order for case 283 was rejected. Improvements are limited to presentation, so keep the offline fallback selected pending user decision.

Full writer evaluation passed 500/500, with exact sentence and structured field verification. It reordered text in 60 cases and rejected 133 field proposals. Case 275 moved a sentence referring to the invitation before the sentence identifying it. Keep the verified offline fallback selected. Final invocation logged 45 calls including one recovered HTTP 503, and 56 cache hits.
