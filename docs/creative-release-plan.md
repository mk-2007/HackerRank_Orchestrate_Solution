# Creative coverage and release plan

The current verified submission is the reference point. Its agent and evidence-only replay both passed 500/500. They gave the same bookings, balances, metrics and rationales. Gemini changed citations in 104 cases, creative recommendations in 52, and comparisons in 29. The next cycle measures what those changes add to a client decision.

## Requirements and remaining coverage

| Challenge requirement | Current evidence | Work to complete |
| --- | --- | --- |
| Use only the brief and reports visible at cutoff | Independent SQL checks and dated citations | Add boundary fixtures for same-day revisions, settlement, and caps that change after cutoff. |
| Optimize the qualifying outcome within the client’s limit | Budget reconciliation, eligibility, pooled rates and 37 worked decisions | Test joint caps, indivisible blocks, equality and zero counts. Explain every changed allocation against the selected submission. |
| Distinguish what viewers saw from measured performance | Exact asset/frame citations and catalog excerpts. Usually one ad is inspected visually | Retrieve each requested delivered arm and record observations separately. Compare actual wording, frame, language, CTA and offer where relevant. |
| Analyze completed comparisons without overclaiming | Historical arms have spend, outcomes and guardrail figures. Some claim checks still depend on prose | Add structured isolation checks for population, assignment, window, placement, offer and creative changes. Keep full-ad and single-element conclusions distinct. |
| Propose a relevant follow-up or production brief | Grounded copy and examples of actionable briefs. Generic edits still occur | Make briefs production-ready and tie the change to observed evidence. Check CTA, restrictions, controls, switching criteria and required result date. |
| Distinguish peer inspiration from benchmarking | Catalog and media are cited. Comparability language can be generic | Require a matched goal, audience, and measurement window for a benchmark. Cite the exact peer detail and adapt it to the client’s offer. |
| Add test prices and compare them against the balance | New evaluator recomputes a single explicit two-arm price and setup fee | Extend independent checks to alternative slots, cohort capacity, delivery length, reporting lag, and equality at the deadline. |
| Deliver one verified CSV and matched reports | Selected code archive passed its own evaluator against its CSV | Produce a final run manifest, record token cost or the basis for estimating it, and finish genuine session exports. |

## Work sequence and exit checks

### 1. Establish mechanical regression checks

- Preserve the selected archive and CSV plus their hashes. Keep candidate and evaluation reports in separate directories.
- Add tests for wrong source ad, wrong timestamp, missing test, omitted fee, wrong post-rollout balance, and a quote that fits exactly.
- Run checks on 37 worked requests and the 500-case reference. Report hard check failures separately from creative quality findings.
- **Completed in this checkpoint.** New price and visual-source checks passed on the saved scored run. The tests reject the wrong observed ad or frame and reconcile straightforward quoted media cost independently.

### 2. Build and audit a creative evaluation set

- Select a fixed, varied sample by request features. Cover delivered-arm comparison, video windows, language and audience, caption-only rules, peer inspiration, and new briefs. Include allocation-only cases to measure unsolicited proposals.
- Write the expected evidence and decision question for each case before reviewing a candidate. Keep reviewed evaluation examples out of generation prompts.
- Grade each requested observation for correct source, correct specific detail, and whether it leads to an actionable recommendation. Unverified observations and unsupported causal claims are failures. Have a reviewer inspect the actual source asset for disputed judgments.
- Record explicit coverage by type, including number of requested assets and number actually inspected. Report missed asks even when spending is correct.
- **Gate.** A useful eval must reject a correct fact attached to the wrong arm, a valid frame outside the required interval, peer benchmark claims with mismatched conditions, and generic advice that omits the requested creative deliverable.

### 3. Retrieve and compare creative evidence

- Create a typed request specification with exact source spans for requested assets, creative elements, conditions and decision questions. Use model interpretation for paraphrases, with validation against the client request. Route by the requested operation and evidence, without case or brand IDs in behavior.
- Join test arms to their recorded deliveries and catalog assets. When the request compares creative, retrieve the relevant evidence for each arm. Inspect documented time windows or exact placements before sampling exploratory frames.
- Have Gemini return literal observations such as subject, action, legible on-screen text, language and CTA, with an asset or frame index. Validate the index against supplied media. Model uncertainty or missing media becomes an explicit limitation. Use catalog copy for copy-only evidence.
- Compare the verified observations with each other and with the experiment design. Python applies eligibility and computes performance. Attribute lift to an individual element only when evidence isolates it.
- **Gate.** Show side-by-side evidence for requested arms on the fixed evaluation set, explain every financing change, and run edge fixtures for missing assets, multi-asset carousels, invalid timestamps, language mismatch and several simultaneous edits.

### 4. Make recommendations usable and measure Gemini’s contribution

- Generate briefs from verified facts for scene or copy, headline and CTA. Allow creative proposals to introduce a new concept while keeping claims, prices, offer terms, and asset observations tied to sources.
- A future test identifies the control and treatment, holds relevant conditions fixed, and states the qualifying outcome, guardrail, cost and result date when applicable.
- Compare model-enabled and evidence-only outcomes on the same cases. Use a reviewer to validate all pilot changes. Report concrete creative improvements, unsupported statements and requests still underanswered. Track fresh requests, retries, checkpoint hits and time.
- **Gate.** Promote only if the creative audit improves without unsupported observations, unsolicited changes, or unexplained spending changes. A schema pass alone does not close this phase.

### 5. Verify and ship

- Run the worked suite and the 500-case budget and evidence audit. Review every changed allocation and any creative failures. Keep a copy of the verified fallback and do not replace it on an interrupted run.
- Package the candidate code, evaluator, dependencies, run metadata, traces and reports together. Extract and run the evaluator against the exact CSV. Record file hashes and verify the latest payload with the packaging guide.
- Export genuine coding sessions. Include the development log and inner trace archive in the transcript ZIP. Verify both archive levels, then confirm upload acceptance.
- Use one commit for each independently verified change. Keep local development log entries and link relevant evaluation evidence from the code review.

[Original challenge requirements](../problem_statement.md) · [Submission contract](../SUBMISSION.md)

### Delivered-arm checkpoint

An explicit request to compare delivered cuts now reviews each recorded arm through its delivery ID. Shared video files can have separate playback windows, so the observation uses frames inside the recorded window for that delivery. The evaluator checks the ad, asset path, timestamp, citation, and arm coverage. If an observation is unavailable, the comparison reports the gap.

The regression fixture uses a single shared video with distinct playback windows. It rejects a valid frame transferred to the wrong arm and a missing arm. A two-case offline smoke test inspected media with synthetic response text to verify the wiring. Actual manually reviewed frames confirmed that the earlier AT&T window shows the same-phone message and the later window shows the four-line pricing. Gemini validation of the new per-arm prompts is the next gate.

The first live check passed both cases and captured all four delivered-arm observations. The descriptions matched the frames, but omitted the legible messages that distinguished the cuts. The dedicated delivered-cut prompt now prioritizes readable copy and offer qualifiers. Its selected-frame binding passed the unit suite. A second live check is needed to measure the change in observation quality.

### Signed placement eligibility checkpoint

The planner compares the current signed body-copy condition to the delivered catalog copy. The script check detects incompatibility with supported scripts and does not infer language from a shared script, audience locale, image or CTA. The evaluator queries the cutoff-visible signed rule separately. In the scored cache replay, the Telugu booking is the sole changed allocation and all decision metrics match the previous run.

The opt-in `--verify-placement-media` path requests positive visual clearance against the current signed note. The model receives only sampled in-window frames and their times. The planner withholds spend when a required cue is unverified. Each clearance trace records the signed limit ID, delivery, asset, frame and observation. The evaluator rejects a booking without matching in-window evidence. This applies to explicit video conditions; manual review remains necessary to judge whether the text and frames support the model's conclusion.

Use the selected 5-case pilot to review the language pair, two delivered-cut requests and the forward-facing footage requirement. Offline and mocked checks test the fail-closed behavior and source binding. Validate real model observations before promoting a strict-media candidate.
