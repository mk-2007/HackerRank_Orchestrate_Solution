# Handoff pilot before and after

Same 25 scored cases. Old text is the original live handoff pilot. New text is the cache-only replay with the two checks. All prompt strings match the previous commit. The replay reused 17 cached responses and made zero provider calls. Three writer batches and two coverage-review batches had new cache keys because rejection feedback and accepted groups changed. Missing writer responses kept the original deterministic plan. The replay wrote 14 plans, kept 11 fallbacks and passed 25/25. Allocations, balances, decision metrics and citations match on all 25.

## Manual review of false or weak text

- Case 80, old: “the creative edit lowered the cost per outcome” treats a joint opening-line and CTA change as an isolated edit. The check rejects that actual rationale. The replay states the observed cost and guardrail without attributing the result to the edit.
- Case 138, old: the explanation gave the $46 balance but omitted the $46 test cost. The check rejects that actual rationale. The replay restores the explicitly labeled test total.
- Case 132: the new rationale explains the booking but omits the requested placement-specific creative handling. The old rationale discussed the Apple Watch close-up.
- Cases 80 and 318: the completed comparison remains available in the structured results. The new rationale gives little or no guidance on what could validly be repeated, and case 80 could explain the two simultaneous changes explicitly.
- Case 275: “to improve engagement” is an untested design objective. The brief could make that uncertainty explicit. The scene, headline, CTA and sourced peer invitation remain present.
- Case 459: the rationale explains the booking, while the timing and enrollment constraints appear in the proposed-test fields. The buyer has to read those fields to see why neither slot is recommended.
- Cases 392 and 618: the proposed edits still refer generically to the qualifying action. The requested finance example or workflow could be made more specific.
- Case 619: the fallback gives the unallocated amount and the supported booking, but the 10-outcome requirement and pending candidate are clearer in the old rationale.
- Several rationales end in broad conditions such as changed caps or changed performance. They are weaker than naming an evidence threshold or a specific new report.

## All 25 cases

### case_80

**Old live pilot**

The booking is funded at $140.00 for ad_178 in scope_221, with an unallocated balance of $0.00. We can claim that the creative edit lowered the cost per outcome to 4.4 USD while maintaining the live mode misrouting rate at 0.95%, which satisfies the <= 2% requirement. We could repeat this in scope_221 on the LinkedIn feed in US Eastern. Tempting alternatives like ad_107 were rejected because their cost per outcome was higher at 8.81 USD. Ad_108 was rejected because its scope was ineligible. Changes to the plan would occur if performance metrics breached the secondary limit or if budget constraints shifted.

**New cache-only replay**

The booking funds ad_178 in scope_221 with an allocation of 140.00 USD, leaving an unallocated balance of 0.00 USD. This plan is selected because ad_178 delivers a confirmed cost per outcome of 4.40 USD and a live-mode misrouting rate of 0.95%, which satisfies the required threshold of 2.0% or less. Tempting alternatives such as ad_107 were rejected because they resulted in a higher cost per outcome of 8.81 USD under the same scope. Another alternative, ad_108, was rejected because its placement (scope_222) is ineligible for funding under the current campaign rules. Changes in audience targeting, placement, or a reversion of the creative would alter this funding plan.

Writer outcome: written.

### case_106

**Old live pilot**

The booking allocates $150.00 to ad_117 in scope_1118, leaving an unallocated balance of $0.00. This spend is supported because cost_per_outcome is 5.15 USD and eligible_soundgear_clips_return_rate is 8.33%, which meets the applicable <= 10% rule. Alternative allocations were rejected because their metrics or scopes did not match the verified performance criteria. The plan would change if return rates exceeded the 10% limit or if delivery extract metrics shifted outside acceptable thresholds. Anker soundcore cannot be used to set an engagement target as peer data lacks verified matching cohorts.

Creative edit: Test the same visual technique with the client's own product, keeping the current offer and CTA, inspired by ad_122 media/anker-soundcore/aeroclip-reviewer-call-clarity-preview-2595000334340609.jpg: A man holding up an Anker earbud.

Test arms: current approved creative | single proposed creative edit

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and eligible_soundgear_clips_return_rate is <= 10% after both arms settle.

**New cache-only replay**

Use the peer creative as inspiration only. Matching peer delivery, offer and attribution are unverified. A client performance benchmark requires comparable cohorts, offers and attribution. Fund ad_117 in scope_1118 at $150.00. cost_per_outcome is 5.15 USD and eligible_soundgear_clips_return_rate is 8.33% under the applicable <= 10% rule.

Creative edit: Test the same visual technique with the client's own product, keeping the current offer and CTA.

Test arms: current approved creative | single proposed creative edit

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and eligible_soundgear_clips_return_rate is <= 10% after both arms settle.

Writer outcome: fallback.

### case_132

**Old live pilot**

The booking is funded at $125.00 for ad_09 in scope_1127, with an unallocated balance of $0.00. We can fund ad_09 under the placement review while keeping the Apple Watch close-up visible. Holiday pickup availability should not lead the ad because the approved copy for ad_09 starts with the product name and offer rather than the pickup prompt. Alternative ad_145 was rejected because its scope is ineligible, and ad_11 was rejected in favor of ad_09's max confirmed outcomes profile under the limit. Changes to the plan would occur if fulfillment rates exceeded the 6% limit or if placement eligibility changed.

**New cache-only replay**

The booking funds ad_09 in scope_1127 with an allocation of 125.00 USD, leaving an unallocated balance of 0.00 USD. This selection is justified because ad_09 delivers max confirmed outcomes of 170.0 count with a late gift fulfillment rate of 4.17%, successfully meeting the required secondary limit of 6% or less. Alternative ad variants such as ad_11 achieved the same confirmed outcome count but were not selected due to booking configuration, while ad_145 was rejected because its scope (scope_1128) is marked ineligible. Changes to placement eligibility, budget constraints, or performance metrics would require a revision of this funding plan.

Writer outcome: written.

### case_138

**Old live pilot**

The booking funds ad_21 in scope_295 at 58.00 USD and ad_23 in scope_296 at 77.00 USD, leaving an unallocated balance of 46.00 USD. This plan is selected because both funded bookings satisfy their respective cost per outcome and keep the rejected eligible area claim rate within the required limit of 8% or less. Alternative placements or variants like ad_23 in scope_295 were rejected because they exceeded the secondary limit with a rate of 10.17%. The remaining 46.00 USD unallocated balance is held because no further eligible, capped spend is supported by confirmed metrics and booking terms. Changes in regional eligibility or performance rates would alter this allocation.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and rejected_eligible_area_claim_rate is <= 8% after both arms settle.

**New cache-only replay**

The two-arm test needs $46.00. The $46.00 balance allows $23.00 per arm after any fixed fee, with a $0.00 headroom. Fund ad_21 in scope_295 at $58.00. cost_per_outcome is 4.67 USD and rejected_eligible_area_claim_rate is 5.88% under the applicable <= 8% rule. Fund ad_23 in scope_296 at $77.00. cost_per_outcome is 6.22 USD and rejected_eligible_area_claim_rate is 6.25% under the applicable <= 8% rule. Leave $46.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and rejected_eligible_area_claim_rate is <= 8% after both arms settle.

Writer outcome: fallback.

### case_166

**Old live pilot**

The booking is funded at $145.00 for ad_179 in scope_223, with an unallocated balance of $0.00. We can claim that the individual creative edit achieved a cost per outcome of 4.67 USD with an 8.54% post-publish verification failure rate, meeting the <= 10% rule. We could repeat this in scope_223 on YouTube in feed in the Northeast region. Alternative ad_113 was rejected because its cost per outcome was higher at 10.61 USD. Ad_114 was rejected because its scope was ineligible. Changes to the plan would occur if verification failure rates exceeded the limit or if the target audience changed.

**New cache-only replay**

The booking funds ad_179 in scope_223 with an allocation of 145.00 USD, leaving an unallocated balance of 0.00 USD. This booking is confirmed because ad_179 delivers a lower cost per outcome of 4.67 USD while maintaining a post-publish verification failure rate of 8.54%, which satisfies the required threshold of 10% or less. Tempting alternatives like ad_113 were rejected because they resulted in a higher cost per outcome of 10.61 USD under the same scope. Other alternatives such as ad_114 were not funded because their placement (scope_224) is ineligible. Any changes to regional eligibility, verification failure thresholds, or creative assets would alter this plan.

Writer outcome: written.

### case_173

**Old live pilot**

The booking is funded at $145.00 for ad_68 in scope_736, leaving an unallocated balance of $0.00. The next spend would be backed by scope_736 for fulfilled featured multipack orders because it delivered the most efficient cost per outcome at 4.43 USD while maintaining a stock-related cancellation rate of 5.38%, well under the <= 8% limit. The breakdown by scope and ad variant matters because it reveals regional and creative efficiencies that aggregate metrics obscure. Alternative scopes like scope_735 and scope_737, and alternative ad variants like ad_67 in scope_736, were rejected due to higher costs per outcome or ineligible scope status. Changes to the plan would occur if stock cancellation rates increased beyond the limit or if scope eligibility changed.

**New cache-only replay**

The booking allocates $145.00 to ad_variant_id ad_68 in scope_id scope_736, leaving an unallocated balance of $0.00. This placement delivers the most efficient qualified delivery with a cost per outcome of 4.43 USD. The stock-related cancellation rate is 5.38%, which successfully meets the required limit of <= 8%. Tempting alternatives such as ad_67 in scope_736 were rejected due to a higher cost per outcome of 11.62 USD. The current plan would change if efficiency metrics shift or if audience availability drops below the required threshold.

Writer outcome: written.

### case_233

**Old live pilot**

The booking allocates $96.00 to ad_28 in scope_301 and $75.00 to ad_29 in scope_302, leaving an unallocated balance of $44.00. For ad_28 in scope_301, the cost per outcome is 3.58 USD and the transfer failure rate is 7.55%, meeting the <= 10% limit. For ad_29 in scope_302, the cost per outcome is 4.43 USD and the transfer failure rate is 7.84%, also meeting the <= 10% limit. Tempting test alternatives were rejected because the available test budget of $44.00 falls short of the required $64.00. The plan would change if additional test funding were approved or if rollout caps were increased.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and number_transfer_failure_rate is <= 10% after both arms settle.

**New cache-only replay**

The booking allocates $96.00 to ad_28 in scope_301 and $75.00 to ad_29 in scope_302, leaving an unallocated balance of $44.00. For ad_28 in scope_301, the cost per outcome is 3.58 USD and the transfer failure rate is 7.55%, meeting the <= 10% limit. For ad_29 in scope_302, the cost per outcome is 4.43 USD and the transfer failure rate is 7.84%, also meeting the <= 10% limit. Tempting test alternatives were rejected because the available test budget of $44.00 falls short of the required $64.00. The plan would change if additional test funding were approved or if rollout caps were increased.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and number_transfer_failure_rate is <= 10% after both arms settle.

Writer outcome: written.

### case_234

**Old live pilot**

The booking allocates the entire budget of $145.00 to ad_variant_id ad_114 in scope_788. Under this allocation, the observed cost_per_outcome is 5.25 USD and the post_publish_verification_failure_rate is 6.67%, satisfying the secondary operator limit of <= 10%. Alternative placements and ad variants were rejected because they produced higher costs per outcome, such as ad_113 in scope_788 at 12.08 USD or ad_114 in scope_787 at 10.98 USD. The unallocated balance is 0.0 USD. The plan would change if updated delivery metrics show a shift in efficiency or if scope caps are adjusted for eligible regions.

**New cache-only replay**

The booking allocates $145.00 to ad_variant_id ad_114 in scope_id scope_788, leaving an unallocated balance of $0.00. This selection is backed by the most efficient qualified delivery with a cost per outcome of 5.25 USD. The post-publish verification failure rate is 6.67%, safely below the required limit of <= 10%. Alternative placements like ad_113 in scope_788 were rejected due to a higher cost per outcome of 12.08 USD. The plan would change if verification failure rates increased above the limit or if regional outcome costs shifted.

Writer outcome: written.

### case_275

**Old live pilot**

The booking allocates $130.00 to ad_76 in scope_257, leaving an unallocated balance of $25.00. Ad_76 delivers a confirmed cost per outcome of 6.32 USD and a dealer no-show rate of 13.64%, which meets the <= 18% limit. Ad_75 was rejected due to an unacceptable dealer no-show rate of 33.33%. The creative concept borrows the explicit test-drive focus from Ford Pro UK's ad_77 to improve engagement. The plan would change if no-show rates rise above the limit or if additional regional budget becomes available.

Creative edit: Scene: show the Kangoo E-Tech electric at a participating dealer, with a fleet buyer inspecting the vehicle. Headline: Book a Kangoo E-Tech electric test drive. CTA: Book Now.

Test arms: current approved creative | single proposed creative edit

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and dealer_no_show_rate is <= 18% after both arms settle.

**New cache-only replay**

The booking allocates $130.00 to ad_76 in scope_257, leaving an unallocated balance of $25.00. Ad_76 delivers a confirmed cost per outcome of 6.32 USD and a dealer no-show rate of 13.64%, which meets the <= 18% limit. Ad_75 was rejected due to an unacceptable dealer no-show rate of 33.33%. The creative concept borrows the explicit test-drive focus from Ford Pro UK's ad_77 to improve engagement. The plan would change if no-show rates rise above the limit or if additional regional budget becomes available.

Creative edit: Scene: show the Kangoo E-Tech electric at a participating dealer, with a fleet buyer inspecting the vehicle. Headline: Book a Kangoo E-Tech electric test drive. CTA: Book Now.

Test arms: current approved creative | single proposed creative edit

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and dealer_no_show_rate is <= 18% after both arms settle.

Writer outcome: written.

### case_282

**Old live pilot**

The booking allocates $150.00 to ad_variant_id ad_34 in scope_id scope_471, leaving an unallocated balance of $0.00. Ad_34 yields a confirmed net value of 443.38 USD and an eligible case return rate of 7.25%, meeting the <= 10% limit. Based on historical conversion, it projects 25 whole qualifying outcomes, resulting in a net value of $68.75 after accounting for incentives and the reservation price. Ad_33 was rejected because ad_34 delivers superior financial contribution under the signed terms. The plan would change if return rates exceed the 10% threshold or if net contribution values decline.

**New cache-only replay**

The booking allocates $150.00 to ad_variant_id ad_34 in scope_id scope_471, leaving an unallocated balance of $0.00. Ad_34 yields a confirmed net value of 443.38 USD and an eligible case return rate of 7.25%, meeting the <= 10% limit. Based on historical conversion, it projects 25 whole qualifying outcomes, resulting in a net value of $68.75 after accounting for incentives and the reservation price. Ad_33 was rejected because ad_34 delivers superior financial contribution under the signed terms. The plan would change if return rates exceed the 10% threshold or if net contribution values decline.

Writer outcome: written.

### case_283

**Old live pilot**

The booking allocates $160.00 to ad_41 in scope_1210, leaving an unallocated balance of $0.00. This allocation makes sense because cost_per_outcome is 6.92 USD and eligible_fold8_return_rate is 7.69%, which is within the applicable <= 10% rule. Alternative choices were rejected due to inferior cost efficiency or scope limitations. The plan would change if return rates exceeded the 10% ceiling. Google Pixel cannot directly set client targets since peer delivery and attribution remain unverified.

Creative edit: Test the same visual technique with the client's own product, keeping the current offer and CTA, inspired by ad_44 media/google-pixel/hilight-messaging-feature-preview-1961730711459941.jpg: smartwatch displaying a notification message saying You're glowing.

Test arms: current approved creative | single proposed creative edit

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and eligible_fold8_return_rate is <= 10% after both arms settle.

**New cache-only replay**

Use the peer creative as inspiration only. Matching peer delivery, offer and attribution are unverified. A client performance benchmark requires comparable cohorts, offers and attribution. Fund ad_41 in scope_1210 at $160.00. cost_per_outcome is 6.92 USD and eligible_fold8_return_rate is 7.69% under the applicable <= 10% rule.

Creative edit: Test the same visual technique with the client's own product, keeping the current offer and CTA.

Test arms: current approved creative | single proposed creative edit

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and eligible_fold8_return_rate is <= 10% after both arms settle.

Writer outcome: fallback.

### case_303

**Old live pilot**

We fund ad_33 in scope_1225 at $150.00 with $0.00 unallocated balance. cost_per_outcome is observed at 4.42 USD and eligible_case_return_rate is observed at 8.0%, meeting the <= 10% limit. Tempting alternatives like ad_34 in scope_1225 were not booked because ad_33 matched the required placement terms. A plan change would require updated signed placement notes or modified budget caps.

**New cache-only replay**

We fund ad_33 in scope_1225 at $150.00 with $0.00 unallocated balance. cost_per_outcome is observed at 4.42 USD and eligible_case_return_rate is observed at 8.0%, meeting the <= 10% limit. Tempting alternatives like ad_34 in scope_1225 were not booked because ad_33 matched the required placement terms. A plan change would require updated signed placement notes or modified budget caps.

Writer outcome: written.

### case_318

**Old live pilot**

We fund ad_154 in scope_156 at $155.00 with $0.00 unallocated balance. cost_per_outcome is observed at 3.83 USD and invalid_estimate_rate is observed at 6.9%, meeting the <= 8% limit. Tempting alternatives like ad_37 in scope_156 were rejected due to a higher cost_per_outcome of 8.71 USD. A plan change would require different verified cost efficiency or expanded geographic scope limits.

**New cache-only replay**

We fund ad_154 in scope_156 at $155.00 with $0.00 unallocated balance. cost_per_outcome is observed at 3.83 USD and invalid_estimate_rate is observed at 6.9%, meeting the <= 8% limit. Tempting alternatives like ad_37 in scope_156 were rejected due to a higher cost_per_outcome of 8.71 USD. A plan change would require different verified cost efficiency or expanded geographic scope limits.

Writer outcome: written.

### case_325

**Old live pilot**

We fund ad_46 in scope_1238 at $120.00 with $0.00 unallocated balance. cost_per_outcome is observed at 4.86 USD and failed_guide_delivery_rate is observed at 4.08%, meeting the <= 8% limit. Tempting alternatives like ad_47 in scope_1238 were rejected because they showed a higher cost_per_outcome of 6.07 USD. A plan change would require superior verified metrics from alternative scopes.

**New cache-only replay**

We fund ad_46 in scope_1238 at $120.00 with $0.00 unallocated balance. cost_per_outcome is observed at 4.86 USD and failed_guide_delivery_rate is observed at 4.08%, meeting the <= 8% limit. Tempting alternatives like ad_47 in scope_1238 were rejected because they showed a higher cost_per_outcome of 6.07 USD. A plan change would require superior verified metrics from alternative scopes.

Writer outcome: written.

### case_374

**Old live pilot**

The booking funds ad_33 in scope_305 at $88.00 and ad_34 in scope_306 at $82.00, leaving an unallocated balance of $37.00. These allocations are supported because their respective cost_per_outcome and return rates of 6.38% and 6.82% meet the <= 10% limit. Alternative options were rejected because they violated return rate limits or budget caps. The proposed test cannot be fully funded because the $56.00 estimated cost exceeds the $37.00 available balance, creating a $19.00 shortfall. The plan would change if additional budget were allocated to cover the test deficit.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and eligible_case_return_rate is <= 10% after both arms settle.

**New cache-only replay**

The two-arm test needs $56.00. The $37.00 balance allows $10.50 per arm after any fixed fee, with a $19.00 shortfall. Fund ad_33 in scope_305 at $88.00. cost_per_outcome is 5 USD and eligible_case_return_rate is 6.38% under the applicable <= 10% rule. Fund ad_34 in scope_306 at $82.00. cost_per_outcome is 7.14 USD and eligible_case_return_rate is 6.82% under the applicable <= 10% rule. Leave $37.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and eligible_case_return_rate is <= 10% after both arms settle.

Writer outcome: fallback.

### case_389

**Old live pilot**

The booking funds ad_54 in scope_527 at $130.00, leaving $0.00 unallocated. For ad_54 in scope_527, the cost_per_outcome is confirmed at 4.17 USD and the target company share of booked demos is 75.0%, which meets the required >= 75% rule. Alternative ad_55 in scope_527 was rejected because its target company share of booked demos is 72.0%, failing the limit. The plan would change if the target company share requirement or budget constraints were adjusted.

**New cache-only replay**

The booking funds ad_54 in scope_527 at $130.00, leaving $0.00 unallocated. For ad_54 in scope_527, the cost_per_outcome is confirmed at 4.17 USD and the target company share of booked demos is 75.0%, which meets the required >= 75% rule. Alternative ad_55 in scope_527 was rejected because its target company share of booked demos is 72.0%, failing the limit. The plan would change if the target company share requirement or budget constraints were adjusted.

Writer outcome: written.

### case_392

**Old live pilot**

The booking allocates $80.00 to ad_24 in scope_1421 and $60.00 to ad_25 in scope_1422, resulting in an unallocated balance of $0.00. This spend is supported because cost_per_outcome for ad_24 is 5.70 USD with a 4.60% failed delivery rate, and ad_25 is 8.14 USD with a 5.68% failed delivery rate, both satisfying the <= 8% rule. Alternative bookings were rejected to stay within the $140 budget limit. The plan would change if the draft creative test receives formal approval and additional funds become available.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and failed_guide_delivery_rate is <= 8% after both arms settle.

**New cache-only replay**

Keep the proposed comparison outside today's booking. Revisit after approval and after both randomized arms settle. Fund ad_24 in scope_1421 at $80.00. cost_per_outcome is 5.7 USD and failed_guide_delivery_rate is 4.6% under the applicable <= 8% rule. Fund ad_25 in scope_1422 at $60.00. cost_per_outcome is 8.14 USD and failed_guide_delivery_rate is 5.68% under the applicable <= 8% rule.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and failed_guide_delivery_rate is <= 8% after both arms settle.

Writer outcome: fallback.

### case_446

**Old live pilot**

The booking allocates $51.00 to ad_102 in scope_323 and $71.00 to ad_101 in scope_324, leaving an unallocated balance of $54.00. These allocations are justified because cost_per_outcome and paid_pickup_cancellation_rates of 4.17% and 6.67% satisfy the <= 8% rule. Alternative variations like ad_101 in scope_323 were rejected because their cancellation rate of 10.71% exceeded the limit. The $54.00 unallocated balance fits the test requirement of $54.00 ($27.00 per arm), supporting the proposed evaluation. The plan would change if the test results show no improvement in cost_per_outcome.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and paid_pickup_cancellation_rate is <= 8% after both arms settle.

**New cache-only replay**

The two-arm test needs $54.00. The $54.00 balance allows $27.00 per arm after any fixed fee, with a $0.00 headroom. Fund ad_102 in scope_323 at $51.00. cost_per_outcome is 5.05 USD and paid_pickup_cancellation_rate is 4.17% under the applicable <= 8% rule. Fund ad_101 in scope_324 at $71.00. cost_per_outcome is 7.07 USD and paid_pickup_cancellation_rate is 6.67% under the applicable <= 8% rule. Leave $54.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and paid_pickup_cancellation_rate is <= 8% after both arms settle.

Writer outcome: fallback.

### case_459

**Old live pilot**

Fund ad_24 in scope_1306 at $110.00. cost_per_outcome is 5.29 USD and failed_guide_delivery_rate is 4.65% under the applicable <= 8% rule. Leave $30.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

Creative edit: Lead with the specific guide topic in the opening line. Keep the PDF, CTA, and placement fixed.

Test arms: Current approved copy | Revised copy: Lead with the specific guide topic in the opening line. Keep the PDF, CTA, and placement fixed.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and failed_guide_delivery_rate is <= 8% after both arms settle.

**New cache-only replay**

Fund ad_24 in scope_1306 at $110.00. cost_per_outcome is 5.29 USD and failed_guide_delivery_rate is 4.65% under the applicable <= 8% rule. Leave $30.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

Creative edit: Lead with the specific guide topic in the opening line. Keep the PDF, CTA, and placement fixed.

Test arms: Current approved copy | Revised copy: Lead with the specific guide topic in the opening line. Keep the PDF, CTA, and placement fixed.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and failed_guide_delivery_rate is <= 8% after both arms settle.

Writer outcome: fallback.

### case_490

**Old live pilot**

The two-arm test needs $56.00. The $41.00 balance allows $20.50 per arm after any fixed fee, with a $15.00 shortfall. Fund ad_75 in scope_317 at $85.00. cost_per_outcome is 4.52 USD and dealer_no_show_rate is 16% under the applicable <= 18% rule. Fund ad_76 in scope_318 at $78.00. cost_per_outcome is 6.5 USD and dealer_no_show_rate is 15.22% under the applicable <= 18% rule. Leave $41.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and dealer_no_show_rate is <= 18% after both arms settle.

**New cache-only replay**

The two-arm test needs $56.00. The $41.00 balance allows $20.50 per arm after any fixed fee, with a $15.00 shortfall. Fund ad_75 in scope_317 at $85.00. cost_per_outcome is 4.52 USD and dealer_no_show_rate is 16% under the applicable <= 18% rule. Fund ad_76 in scope_318 at $78.00. cost_per_outcome is 6.5 USD and dealer_no_show_rate is 15.22% under the applicable <= 18% rule. Leave $41.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and dealer_no_show_rate is <= 18% after both arms settle.

Writer outcome: fallback.

### case_569

**Old live pilot**

The booking allocates $125.00 to ad_51 in scope_1444, leaving $0.00 unallocated. ad_51 is selected because it delivers a higher net value of 5200.0 USD compared to ad_50's 4680.0 USD, while keeping the late gift delivery rate at 4.84% (well under the <= 8% limit). Alternative ad_50 was rejected because its net value contribution is lower. The plan would change if ad_50 demonstrated superior contribution metrics under the required conditions.

**New cache-only replay**

The booking allocates $125.00 to ad_51 in scope_1444, leaving $0.00 unallocated. ad_51 is selected because it delivers a higher net value of 5200.0 USD compared to ad_50's 4680.0 USD, while keeping the late gift delivery rate at 4.84% (well under the <= 8% limit). Alternative ad_50 was rejected because its net value contribution is lower. The plan would change if ad_50 demonstrated superior contribution metrics under the required conditions.

Writer outcome: written.

### case_606

**Old live pilot**

The booking allocates $125.00 to ad_50 in scope_1364, leaving $0.00 unallocated. Spending is directed to ad_50 in scope_1364 because it yields a confirmed net value of 3359.5 USD with a late gift delivery rate of 4.44%, which meets the <= 8% limit. Alternative ad_51 in scope_1364 was rejected because it produces a lower net value of 2319.5 USD and a higher late gift delivery rate of 6.52%. The plan would change if alternative placements or variants demonstrated higher net value performance while complying with delivery limits.

**New cache-only replay**

The booking allocates $125.00 to ad_50 in scope_1364, leaving $0.00 unallocated. Spending is directed to ad_50 in scope_1364 because it yields a confirmed net value of 3359.5 USD with a late gift delivery rate of 4.44%, which meets the <= 8% limit. Alternative ad_51 in scope_1364 was rejected because it produces a lower net value of 2319.5 USD and a higher late gift delivery rate of 6.52%. The plan would change if alternative placements or variants demonstrated higher net value performance while complying with delivery limits.

Writer outcome: written.

### case_612

**Old live pilot**

Fund ad_197 in scope_1371 at $145.00. cost_per_outcome is 23.07 USD and number_transfer_failure_rate is 6.45% under the applicable <= 10% rule.

Creative edit: Test leading with the cited product moment while preserving the approved offer and CTA.

Test arms: current approved creative | single proposed creative edit

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and number_transfer_failure_rate is <= 10% after both arms settle.

**New cache-only replay**

Fund ad_197 in scope_1371 at $145.00. cost_per_outcome is 23.07 USD and number_transfer_failure_rate is 6.45% under the applicable <= 10% rule.

Creative edit: Test leading with the cited product moment while preserving the approved offer and CTA.

Test arms: current approved creative | single proposed creative edit

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and number_transfer_failure_rate is <= 10% after both arms settle.

Writer outcome: fallback.

### case_618

**Old live pilot**

Keep the proposed comparison outside today's booking. Revisit after approval and after both randomized arms settle. Fund ad_41 in scope_1447 at $95.00. cost_per_outcome is 5.43 USD and eligible_fold8_return_rate is 5.56% under the applicable <= 10% rule. Fund ad_42 in scope_1448 at $65.00. cost_per_outcome is 7.96 USD and eligible_fold8_return_rate is 6.67% under the applicable <= 10% rule.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and eligible_fold8_return_rate is <= 10% after both arms settle.

**New cache-only replay**

Keep the proposed comparison outside today's booking. Revisit after approval and after both randomized arms settle. Fund ad_41 in scope_1447 at $95.00. cost_per_outcome is 5.43 USD and eligible_fold8_return_rate is 5.56% under the applicable <= 10% rule. Fund ad_42 in scope_1448 at $65.00. cost_per_outcome is 7.96 USD and eligible_fold8_return_rate is 6.67% under the applicable <= 10% rule.

Creative edit: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Test arms: Current approved copy | Revised copy: Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

Decision rule: Randomly assign eligible viewers. Switch only if the edit improves cost_per_outcome and eligible_fold8_return_rate is <= 10% after both arms settle.

Writer outcome: fallback.

### case_619

**Old live pilot**

The booking allocates $80.00 to ad_82 in scope_647, leaving an unallocated balance of $80.00. For ad_82 in scope_647, the observed cost_per_outcome is 8.91 USD and substitution_rate is 7.53% under the <= 10% limit. Ad variant ad_81 was rejected because its primary cost_per_outcome status is pending and it has not met the requirement of at least 10 confirmed outcomes before funding an unproven option. The plan would change if ad_81 accumulates sufficient confirmed outcomes.

**New cache-only replay**

Fund ad_82 in scope_647 at $80.00. cost_per_outcome is 8.91 USD and substitution_rate is 7.53% under the applicable <= 10% rule. Leave $80.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

Writer outcome: fallback.
