# Orchestrate master prompt progress review

December 13, 2026, 8:54 AM PKT. Target finish is **2:00 PM PKT**, with a **1:00 PM PKT submission freeze**. The last verified implementation commit was **4e7f921** and was synced to the solution remote.

## Current position

The 500-case baseline is the verified submission candidate. Its code archive reproduced the root CSV byte for byte in a clean extraction using saved Gemini responses. The improved agent has passed the 37 worked cases and a 25-case evidence-only pilot. The live structured pilot and transcript archive are the two open deliverables that determine the next steps.

| Master prompt phase | Status | Evidence required to close |
| --- | --- | --- |
| 1. Independent evaluation | Core checks complete. Semantic calibration reviewed, with documented judge errors. | Use manual review for ask coverage. Independently verify signed overrides and alternative net-value accounting before claiming that coverage. |
| 2. Improve the agent | Budget, rationale and recommendation repairs implemented. Structured interpretation is opt-in. | Review the live interpreter on scored requests, including whether it preserves the client’s asks and avoids irrelevant proposals. The planned general-purpose grounded writer and verifier have not been demonstrated. |
| 3. Choose a scored run | Baseline validated on all 500 requests. Improved evidence-only pilot passed 25/25. | Run the live structured pilot if quota allows. Review all 25 plans. Promote an improved run only once all 500 plans, traces and reports are generated and verified before freeze. |
| 4. Package and submit | Baseline code and CSV verified together. Development log exists. | Export genuine coding sessions, verify the transcript archive, select the final matched files and get upload approval. |

## What was evaluated

| Evaluation | Result | What it establishes |
| --- | --- | --- |
| Baseline re-audit | **500/500 passed** in .run/baseline-reaudit | The preserved output passes the updated structural, evidence, budget and applicable arithmetic checks. |
| Worked allocations and balance | **37/37 exact matches** | The improved agent preserves the reference spending decisions in the worked sample. |
| Worked decision metrics | **270/270 primary and 270/270 secondary** | Rounding and missing numerator or denominator differences were corrected. |
| Priced tests | **2/2 reference matches**, up from 0/2 | Both test costs, available balances and affordability decisions match the worked answers. |
| Creative and comparison routing | **37/37** agreement on edit presence and comparison status sets | Previously 25/37 and 27/37. Measures routing on examples used during development. |
| Recommendation relevance | **37/37 passed**, up from 34/37 | The check caught missing sources and a video-opening proposal for a requested sentence. It verifies cited edits, the requested copy format in supported cases, isolation of a single test variable and presence against worked references. |
| Evidence mutations | **4/4 detected** | The evaluator rejected a budget imbalance, a future citation, an unrelated citation and an invented secondary rate. |
| Relevance mutations | **3/3 detected** | The evaluator rejected an unsolicited recommendation against a reference, an unsupported source and a multi-variable experiment. |
| Live judge calibration | **10/10 judgments collected and reviewed** | The judge missed explicit $10 headroom and scored test quality on three allocation-only plans. Use its findings as review prompts. |
| Improved scored pilot dry run | **25/25 passed**, zero model calls | Checks the sampled plans from the evidence-only path, including recommendation relevance. |
| Package reproduction | **500 rows reproduced byte for byte**, zero new model calls | The extracted baseline archive and root output correspond to the same run given the original dataset and saved checkpoints. |

## Agent behavior verified on worked cases

- Retrieved the campaign brief, eligible placements, cutoff reports, caps and creative evidence. Kept pending or ineligible results from authorizing unsupported spend.
- Compared completed arms using historical spend, qualifying outcomes and secondary results. Distinguished observed lift from what the experiment could isolate.
- Checked priced test feasibility and reported $10 headroom or a $20 shortfall with $15 available per arm where applicable.
- Recomputed fixed-cohort scenarios and reported percentage-point distance from client thresholds.
- Answered previously omitted questions about pooled cohorts, attendance, order-start conversion, a conditional cost comparison and remaining capacity.
- Computed standard historical net contribution per dollar and the impact of reversing one credited order. Contract-specific accounting still needs independent coverage.
- Quoted selected copy when requested and attached sources to recommendations. The live test of unfamiliar wording and a full semantic coverage score remain pending.

The worked sample informed development. The results above describe observed behavior on that sample. Citation overlap with the reference includes 749 of 752 reference IDs. Other cited IDs can still be valid and are checked against cutoff evidence separately.

## Finish sequence

1. **Transcript in parallel with evaluation.** Follow the trace guide to export each relevant finished session. Include available hosted conversation exports where applicable and record gaps in log.txt. Stage only task-relevant session files. Place log.txt and agent-trace.zip at the root of chat_transcript.zip and verify both archive levels. No genuine rollout files were found in the workspace locations checked.
2. **Live pilot if quota allows.** Reuse the fixed seed case list in .run/pilot-cached/cases.txt. Use a separate output directory with structured asks enabled. Inspect all 25 plans for client ask coverage, eligibility, guardrails, correct source dates, experiment relevance and unresolved results. Preserve the baseline files while comparing.
3. **Freeze by 1:00 PM PKT.** Use the improved submission only if a live pilot supports promotion and the full 500-row run, evaluator reports and clean-package verification have finished. Otherwise select the verified baseline. A quota reset near 1:00 PM leaves the final hour for packaging and upload.
4. **Finish before 2:00 PM PKT.** Verify archive contents, all 500 parsed CSV case IDs, the scored run reports and usage, and the transcript. Obtain upload approval, upload the three selected files and confirm all were accepted.

## Review references

- [Experiment history and case-level review](code/EXPERIMENTS.md)
- [Reproduction and evaluator commands](code/README.md)
- [Project decisions and checkpoints](PROJECT_MEMORY.md)
- [Submission formats](SUBMISSION.md)
- [Coding-agent trace guide](agent_trace_instructions.md)
