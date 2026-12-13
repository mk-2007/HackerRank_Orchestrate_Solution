# Orchestrate completed work and submission status

December 13, 2026, 9:32 AM PKT. The target is to finish before **2:00 PM PKT**.

**Selected submission:** root code.zip and output.csv from the improved offline run. The 500-case live writer was evaluated and retained for comparison. The remaining deliverable is chat_transcript.zip, followed by upload and acceptance verification.

## 1. Independent evaluation

| Completed check | Verified result |
| --- | --- |
| Raw-data audit | Checks budgets, source and cutoff validity, confirmed outcome and rate arithmetic, and standard historical net value. The original scored baseline passed 500/500 when re-audited. |
| Worked allocation and balance | 37/37 exact matches. |
| Worked decision metrics | 270/270 primary and 270/270 secondary metric entries match. |
| Worked creative and comparisons | 37/37 agreement on edit presence and comparison status sets. The relevance evaluator improved from 34/37 to 37/37 after repairs. |
| Worked priced experiments | 2/2 estimates, balances and affordability decisions match. |
| Deliberate faults | Detected all four budget, date, citation and arithmetic faults and all three recommendation relevance faults. |
| Independent judge | Collected and reviewed ten live judgments. The judge missed explicit budget headroom and graded test quality on allocation-only cases. Manual review informed the final selection. |

The worked cases informed development. The hard checks cover specific failures, while semantic completeness and contract-specific accounting have narrower verification.

## 2. Agent improvements

- The agent retrieves briefs, cutoff reports, creative assets, and signed placement limits. It reconciles the budget and records why spend remains unallocated.
- It compares completed test arms using confirmed outcomes and separates observed differences from causal claims.
- It calculates requested cohort sensitivities, threshold margins, net contribution, pooled outcomes and rates, conditional cost, and remaining capacity.
- It includes one-time experiment fees and distinguishes affordability, enrollment and readout timing. Across the 14 scored media-per-arm requests, the improved run includes all 14 costs and affordability decisions.
- It grounds recommendations in creative evidence and avoids unrelated tests. The improved run removed 21 occurrences of “None CTA.”
- Case 275 uses a general rule based on a new still-image request, a named peer, and matching catalog language. It supplies a proposed scene, headline and CTA, and explains the borrowed test-drive invitation. No case, brand, or vehicle identifier is built into that rule.
- Structured interpretation is available as an opt-in path. The live writer pilot and full run used verified fallback sentences, so they tested presentation rather than fresh structured request interpretation.

## 3. Scored runs and selection

| Run | Verified outcome |
| --- | --- |
| Original scored baseline | 500 cases preserved under .run/phase3. |
| Improved offline run | 500/500 passed with 235 cached Gemini responses and zero new requests. All allocations and unallocated balances match the original scored run. Compared case 275, all 14 priced tests, missing CTA wording, and 20 sampled rows. |
| 25-case live writer pilot | 25/25 passed. Five Gemini requests and no failures. Four cases reordered text. One malformed rationale edit was rejected. |
| 500-case live writer | 500/500 passed. Exact verification confirmed that all source sentences, numbers, IDs, calculations and structured fields were preserved. Sixty cases reordered prose and 133 field proposals were rejected. The run resumed from 56 saved batches and finished with 45 calls in the final invocation, including one recovered HTTP 503. |

**Selection decision:** retain the improved offline run. The live writer made some plans easier to scan, but in case 275 it moved a reference to “that invitation” ahead of the sentence identifying the invitation. The offline version reads more clearly there. No live writer result was copied into the root submission files.

## 4. Submission readiness

| Required file | Status |
| --- | --- |
| code.zip | Ready at repository root. A clean extraction reproduced the selected 500-row CSV byte for byte using saved responses. The archive passed integrity, unique-path and report-content checks. |
| output.csv | Ready at repository root. Verified 500 plans and checked the recorded SHA-256 after the live run. |
| chat_transcript.zip | Pending. Development log exists. Export the genuine sessions, create agent-trace.zip, then package it with log.txt and verify both archive levels. |
| HackerRank upload | Pending. Upload the three verified files and confirm acceptance before 2:00 PM PKT. |

## Evidence and reproduction

- [Detailed experiment history](code/EXPERIMENTS.md)
- [Original versus improved scored comparison](SCORED_CANDIDATE_REVIEW.md)
- [Selected archive and CSV hashes](SUBMISSION_FALLBACK.md)
- [Submission guide](SUBMISSION.md)
- [Coding-agent trace guide](agent_trace_instructions.md)
