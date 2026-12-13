# Scored candidate comparison

December 13, 2026, PKT. Baseline: .run/phase3/output.csv. Candidate: .run/improved500-final/output.csv. The baseline and root submission files are preserved. The candidate reused 235 cached Gemini responses with sockets blocked and made zero new calls. The evaluator, including relevance checks, passed 500/500. The worked replay passed 37/37.

## Allocations and creative

Compared allocation lines and unallocated balances for every parsed case. Both match for all 500, so there are no allocation changes to explain. The literal "None CTA" appeared in 21 baseline rows and zero candidate rows.

Case 275 previously gave a generic copy suggestion. The candidate proposes a dealer scene featuring the Kangoo E-Tech, a test-drive headline, and Book Now. It identifies the explicit test-drive invitation in Ford Pro UK's catalog copy as the borrowed idea and explains its purpose. It cites the client and peer ad records. The proposed scene is a design recommendation. The peer evidence used for the borrowed message is catalog copy. The booking remains $130, with $25 unallocated.

## All 14 media-per-arm requests

Each baseline row proposed a test but omitted its cost and affordability. Candidate costs include the stated one-time fees. A budget fit is an affordability decision. Enrollment and timing need their own evidence when requested.

| Case | Two arms plus fee | Available | Fits |
| --- | ---: | ---: | --- |
| 91 | $48 | $27 | No |
| 113 | $48 | $65 | Yes |
| 121 | $60 | $62 | Yes |
| 122 | $54 | $37 | No |
| 153 | $60 | $43 | No |
| 182 | $60 | $63 | Yes |
| 233 | $64 | $44 | No |
| 352 | $64 | $71 | Yes |
| 374 | $56 | $37 | No |
| 414 | $60 | $41 | No |
| 446 | $54 | $54 | Yes, exactly |
| 490 | $56 | $41 | No |
| 592 | $56 | $57 | Yes |
| 598 | $56 | $65 | Yes |

## Twenty sampled rows

Seed 20261213 over sorted scored case IDs. Compared the client request, allocations and changed response fields. All 20 preserve the booking and balance.

| Cases | Review |
| --- | --- |
| 325, 617, 423, 619, 568, 389, 606, 177, 114, 234, 303, 569 | Decision metrics were the only changed field. Changes include rounded display values and reported secondary cohort counts. Booking, creative, comparisons, citations and rationale were preserved. |
| 282 | Removed an edit from a finance comparison. |
| 283 | Preserved the requested peer-inspired test and cited observation. |
| 392, 618 | Preserved a proposed comparison and explained that pending approval keeps the test outside the current booking. Creative controls remain generic. |
| 459 | Changed the recommendation to opening copy. Standard misses February 25 and Accelerated lacks enrollment. Neither is recommended. |
| 612 | Preserved the requested creative/comparison fields. |
| 318, 80 | Kept recorded A/B analysis and removed a speculative edit. The output can still explain more explicitly where a valid repeat could run. |

## Package and decision

The isolated candidate ZIP was clean-extracted and reproduced the candidate CSV byte for byte using cached responses. Duplicate report entries in the first staging attempt were removed and the rebuilt ZIP passed integrity, unique-path and report-content checks. The candidate has concrete quality gains and no detected budget, cutoff, arithmetic or worked-reference regression. The manual sample still has generic creative controls and follow-up location gaps. Review this report before promoting root artifacts. The live 25-case pilot remains pending until quota reset.
