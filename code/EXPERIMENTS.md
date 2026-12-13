# Evaluation experiments

## Independent audit of the saved worked sample, December 12

Used the existing 37 predictions and their traces. No generation, paid calls or edits to predictions. The existing evaluator passed 37 cases before the change. Adding separate read-only SQL queries still passed 37. A positive control passed and four single-fault copies failed on the intended check: budget imbalance, future report citation, real scope from another case, invented confirmed secondary rate. The first fixture search considered only outcome reports and found no suitable future row. Including secondary reports exercised the cutoff on an actual future publication.

| Worked-answer comparison | Result |
| --- | --- |
| Exact allocations and balance | 37/37 |
| Matching primary metric fields on reference placements | 261/270 |
| Matching secondary metric fields on reference placements | 265/270 |
| Reference IDs cited | 749/752 |
| Cited IDs appearing in reference | 749/1834 |
| Agreement on presence of creative recommendation | 25/37 |
| Agreement on comparison status set | 27/37 |

An extra valid citation can lower overlap precision. Presence agreement does not establish that prose answers the question. The raw SQL audit verifies budget reconciliation, dated source membership, confirmed secondary rates, counts and cost per outcome. Peer selection, contract-specific net value, implied numerical claims in prose, and semantic ask coverage still need independent review. Investigate the 14 metric differences by status, unit and value before changing the planner. The worked set has been used in development.

## Metric reconciliation

Ten metric values differed by one cent or percentage-point hundredth at rounding ties. Using half-even rounding for display resolved them. Four secondary metrics lacked the observed numerator and denominator. Emitting the counts behind each usable rate resolved those differences. Network-blocked sample replay matched 270/270 primary and 270/270 secondary reference metrics, and 37/37 allocations and balances. No new provider calls. The scored submission still uses the baseline. Semantic ask coverage remains open.

## Worked experiment budgets

Worked requests supplying a per-arm price now contribute that price to experiment feasibility. Reference agreement on cost, available balance and affordability improved from 0/2 to 2/2. Both experiments cost $50. The $60 balance leaves $10 headroom; the $30 balance affords $15 per arm and leaves a $20 shortfall. All 37 allocations and 540 reference metric entries still matched on network-blocked replay. Scored predictions were not regenerated. General semantic coverage remains unmeasured.

## Worked creative request routing

On 37 worked requests the agent previously produced 12 unsolicited creative recommendations and 10 extra comparison status sets. It now keeps inspected visual observations in evidence and looks for a request for an edit or experiment before recommending one. Requests for actual selected copy can quote the funded ads. Agreement on recommendation presence improved from 25/37 to 37/37 and comparison status sets from 27/37 to 37/37. Worked allocations, 540 reference metrics and both priced tests still matched. This is development-set routing agreement. The wording gate can miss paraphrases; creative quality and semantic ask coverage remain open.

## Fixed-cohort sensitivity

Three worked questions request a changed count in the same reviewed cohort. The planner now reports four funded-placement scenarios: 2/16 returns (12.50%), 46/50 verified (92.00%), and 2/21 substitutions in each of two cohorts (9.52%). All four breach their respective limits. Checked against the worked rationales. All 37 plans passed on offline replay, with zero new provider calls. Other hypothetical scenarios and paraphrases remain unverified.

## Threshold distances

Worked threshold-distance requests now show the count, denominator, exact-rate distance and threshold verdict. Reviewed two requests: the named regional volume leader was 12 points below its floor; the funded return cohorts had 4.12 and 4.44 points of room. Replayed all 37 worked plans with sockets blocked: 37 passed, no provider calls. This checks the observed phrasings only.

## Standard net value and ten rationale reviews

Independent SQL now checks historical net value when the request provides a unit value under standard media-cost accounting. Two previously passing worked plans failed new rationale checks across four funded placements. Added observed contribution per dollar and ordering, and the one-order reversal impact. Offline replay restored 37/37 and all 540 reference metrics. Signed overrides and alternative accounting still need independent verification.

Reviewer: coding assistant. Seed 20261212, ten sampled worked IDs from sorted IDs without replacement. Provisional judgments compare a specific requested explanation against the written rationale. Other output fields may contain facts the reader could use to reconstruct the answer. Human calibration is pending.

| Case | Question checked | Rationale finding |
| --- | --- | --- |
| 18 | Attendance rates | Gives no-show rates but omits the requested attendance rates. |
| 20 | Delivered share of starts | Both scope-specific conversions are missing. |
| 19 | Conditional revisit | Names the pending ad but omits its cost advantage. |
| 07 | Combined outcomes and failures | Omits both pooled counts. |
| 11 | Volume leader gap | Answers with 20/25 and a 12-point gap. |
| 32 | Isolated framing effect | Identifies the flavor confound. |
| 21 | Return cushions | Gives both requested distances. |
| 637 | Affordable amount and shortfall | Gives $15 per arm and $20 shortfall. |
| 636 | Room above test minimum | Gives $10 headroom. |
| 31 | Room to expand | Gives both costs but omits $7 West Coast capacity. |

## Calculation coverage and calibration packets

Goal: repair five rationale omissions and prepare semantic calibration. Implemented attendance complement, pooled outcomes and rates, order-start conversion, conditional cost and incremental capacity. Verified 26 qualifying outcomes with 2/28 failures, attendance 13/14 and 12/13, conversions 20/37 and 18/52, conditional cost $3.18 versus $3.45, and $7 remaining capacity. Seven worked requests exercised these tools. Full replay twice: 37/37, zero provider calls. Preserved 540 metric matches, both priced tests and all four evidence mutations. Added opt-in quote-validated interpretation and a separate judge with ten reproducible calibration packets. Offline simulated paraphrase and malformed-judgment checks passed. No live extraction, judge calibration or new scored run yet.

## Calibration recovery

Two live judge responses were cached. One gave null score and null reason for test quality on a worked allocation request with no proposed test. The validator now accepts that explicit pair when neither prediction nor worked reference proposes a test; other malformed nonempty responses get one bounded repair. Recovered and validated both reviews offline. Remaining eight reviews need the credentialed terminal.

Nine calibration reviews completed. The tenth response contains a rationale explanation but no numeric grade. Added a single-dimension recovery and validated acceptance/rejection offline. The judge also overlooked the explicit $10 headroom in the submitted rationale; flag this for human calibration before interpreting scores.

## Calibration review and pilot preparation

Read all ten live judge reviews. Confirmed errors: case 636 explicitly states $10 headroom despite a partial verdict, and its recovery grade rejects identifiers present in the worked plan. Three allocation-only plans received test-quality scores. Case 11 was marked missing for wording that defines the success event. Judge scores are diagnostic pending calibration. Re-audited saved 500-case baseline: 500 passed. Fixed random seed 20261213 selected 25 scored requests in .run/pilot-cached/cases.txt. Cache-only replay hit a batch cache miss. Evidence-only dry run: 25 passed. Structured live pilot remains pending.

## Recommendation relevance

The separate relevance check found three failures in the last worked run (34/37). The planner now cites the source of suggested edits and provides explicit copy for supported process-instruction requests. After repair, 37/37 passed with 540 matching metrics and both priced tests. Detected injected unsolicited edit, unsupported source and multi-variable experiment. Twenty-five scored pilot cases passed evidence-only with relevance enabled. Live structured pilot and genuine session export remain pending. The root baseline ZIP and CSV are the fallback for the 14:00 PKT cutoff.
