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
