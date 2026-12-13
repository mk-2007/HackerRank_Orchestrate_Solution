# Explanation patch review

Compared with the previously selected submission. All 500 allocations, unallocated balances, structured decision metrics and evidence references match exactly. The patch changes 500 rationales and 75 creative recommendations and their corresponding test text. The unit test and all 37 worked allocations passed. The relevance evaluator passed 500/500 after replaying 235 cached Gemini responses with network access blocked.

The variant wording describes what to test. It preserves the approved terms and CTA and does not assert that the change already improved performance.

## Ten scored examples

### case_55

**Previous rationale**

Fund ad_47 in scope_338 at $60.00. cost_per_outcome is 5.28 USD and failed_guide_delivery_rate is 5.31% under the applicable <= 8% rule. Leave $60.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_47 in scope_338 at $60.00: cost per outcome is 5.28 USD and failed guide delivery rate is 5.31%, within the <= 8% rule. Leave $60.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. Not funded: ad_46 in scope_338, because its primary result is not confirmed. Not funded: ad_46 in scope_339, because the placement is not eligible. What would change this: ad_47 in scope_338 has 30/565 for failed guide delivery rate; with the cohort unchanged, it still passes with 15 more, but not 16.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "Sizing your next AI deployment?" Variant: open with a direct invitation to the counted action (ai factory guide download) before the current message. Use only approved offer terms. Keep the CTA "Download".

### case_83

**Previous rationale**

Fund ad_76 in scope_356 at $77.00. cost_per_outcome is 11.59 USD and dealer_no_show_rate is 15.93% under the applicable <= 18% rule. Leave $78.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_76 in scope_356 at $77.00: cost per outcome is 11.59 USD and dealer no show rate is 15.93%, within the <= 18% rule. Leave $78.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. Not funded: ad_75 in scope_356, because its primary result is not confirmed. Not funded: ad_75 in scope_357, because the placement is not eligible. What would change this: ad_76 in scope_356 has 72/452 for dealer no show rate; with the cohort unchanged, it still passes with 9 more, but not 10.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "Run a small fleet?" Variant: open with a direct invitation to the counted action (attended kangoo e tech test drive) before the current message. Use only approved offer terms. Keep the CTA "Book Now".

### case_91

**Previous rationale**

The two-arm test needs $48.00. The $27.00 balance allows $13.50 per arm after any fixed fee, with a $21.00 shortfall. Fund ad_58 in scope_313 at $83.00. cost_per_outcome is 4.19 USD and two_channel_publication_failure_rate is 9.43% under the applicable <= 12% rule. Fund ad_61 in scope_314 at $64.00. cost_per_outcome is 5.45 USD and two_channel_publication_failure_rate is 10% under the applicable <= 12% rule. Leave $27.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_58 in scope_313 at $83.00: cost per outcome is 4.19 USD and two channel publication failure rate is 9.43%, within the <= 12% rule. Fund ad_61 in scope_314 at $64.00: cost per outcome is 5.45 USD and two channel publication failure rate is 10%, within the <= 12% rule. Leave $27.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. The two-arm test needs $48.00. The $27.00 balance allows $13.50 per arm after any fixed fee, with a $21.00 shortfall. Not funded: ad_61 in scope_313, because 9/61 (14.75%) breaks the <= 12% two channel publication failure rate rule. What would change this: ad_58 in scope_313 has 5/53 for two channel publication failure rate; with the cohort unchanged, it still passes with 1 more, but not 2. What would change this: ad_61 in scope_314 has 5/50 for two channel publication failure rate; with the cohort unchanged, it still passes with 1 more, but not 2.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "Schedule a test post
Open on the calendar" Variant: open with a direct invitation to the counted action (first two channel cross post) before the current message. Use only approved offer terms. Keep the CTA "Schedule a test post".

### case_121

**Previous rationale**

The two-arm test needs $60.00. The $62.00 balance allows $28.00 per arm after any fixed fee, with a $2.00 headroom. Fund ad_92 in scope_319 at $52.00. cost_per_outcome is 3.54 USD and eligible_air_monarch_iv_return_rate is 7.55% under the applicable <= 10% rule. Fund ad_93 in scope_320 at $70.00. cost_per_outcome is 4.84 USD and eligible_air_monarch_iv_return_rate is 8.16% under the applicable <= 10% rule. Leave $62.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_92 in scope_319 at $52.00: cost per outcome is 3.54 USD and eligible air monarch iv return rate is 7.55%, within the <= 10% rule. Fund ad_93 in scope_320 at $70.00: cost per outcome is 4.84 USD and eligible air monarch iv return rate is 8.16%, within the <= 10% rule. Leave $62.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. The two-arm test needs $60.00. The $62.00 balance allows $28.00 per arm after any fixed fee, with a $2.00 headroom. Not funded: ad_93 in scope_319, because 8/61 (13.11%) breaks the <= 10% eligible air monarch iv return rate rule. What would change this: ad_92 in scope_319 has 4/53 for eligible air monarch iv return rate; with the cohort unchanged, it still passes with 1 more, but not 2. What would change this: ad_93 in scope_320 has 4/49 for eligible air monarch iv return rate; with the cohort unchanged, one more counted case would break it.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "A trainer for days on and off the field." Variant: open with a direct invitation to the counted action (retained air monarch iv order) before the current message. Use only approved offer terms. Keep the CTA "Shop Now".

### case_122

**Previous rationale**

The two-arm test needs $54.00. The $37.00 balance allows $18.50 per arm after any fixed fee, with a $17.00 shortfall. Fund ad_102 in scope_325 at $68.00. cost_per_outcome is 5.05 USD and paid_pickup_cancellation_rate is 4.17% under the applicable <= 8% rule. Fund ad_101 in scope_326 at $71.00. cost_per_outcome is 7.07 USD and paid_pickup_cancellation_rate is 6.67% under the applicable <= 8% rule. Leave $37.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_102 in scope_325 at $68.00: cost per outcome is 5.05 USD and paid pickup cancellation rate is 4.17%, within the <= 8% rule. Fund ad_101 in scope_326 at $71.00: cost per outcome is 7.07 USD and paid pickup cancellation rate is 6.67%, within the <= 8% rule. Leave $37.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. The two-arm test needs $54.00. The $37.00 balance allows $18.50 per arm after any fixed fee, with a $17.00 shortfall. Not funded: ad_101 in scope_325, because 6/56 (10.71%) breaks the <= 8% paid pickup cancellation rate rule. What would change this: ad_102 in scope_325 has 2/48 for paid pickup cancellation rate; with the cohort unchanged, it still passes with 1 more, but not 2. What would change this: ad_101 in scope_326 has 3/45 for paid pickup cancellation rate; with the cohort unchanged, one more counted case would break it.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "Which tiramisu tea are you picking up?" Variant: open with a direct invitation to the counted action (fulfilled paid featured tiramisu drink order) before the current message. Use only approved offer terms.

### case_138

**Previous rationale**

The two-arm test needs $46.00. The $46.00 balance allows $23.00 per arm after any fixed fee, with a $0.00 headroom. Fund ad_21 in scope_295 at $58.00. cost_per_outcome is 4.67 USD and rejected_eligible_area_claim_rate is 5.88% under the applicable <= 8% rule. Fund ad_23 in scope_296 at $77.00. cost_per_outcome is 6.22 USD and rejected_eligible_area_claim_rate is 6.25% under the applicable <= 8% rule. Leave $46.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_21 in scope_295 at $58.00: cost per outcome is 4.67 USD and rejected eligible area claim rate is 5.88%, within the <= 8% rule. Fund ad_23 in scope_296 at $77.00: cost per outcome is 6.22 USD and rejected eligible area claim rate is 6.25%, within the <= 8% rule. Leave $46.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. The two-arm test needs $46.00. The $46.00 balance allows $23.00 per arm after any fixed fee, with a $0.00 headroom. Not funded: ad_23 in scope_295, because 6/59 (10.17%) breaks the <= 8% rejected eligible area claim rate rule. What would change this: ad_21 in scope_295 has 3/51 for rejected eligible area claim rate; with the cohort unchanged, it still passes with 1 more, but not 2. What would change this: ad_23 in scope_296 has 3/48 for rejected eligible area claim rate; with the cohort unchanged, one more counted case would break it.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "What if you could send a free gift, in secret, to someone special?" Variant: open with a direct invitation to the counted action (gift claim) before the current message. Use only approved offer terms. Keep the CTA "Learn More".

### case_153

**Previous rationale**

The two-arm test needs $60.00. The $43.00 balance allows $15.50 per arm after any fixed fee, with a $17.00 shortfall. Fund ad_54 in scope_309 at $80.00. cost_per_outcome is 4.08 USD and qualified_demo_no_show_rate is 17.31% under the applicable <= 20% rule. Fund ad_55 in scope_310 at $73.00. cost_per_outcome is 5.1 USD and qualified_demo_no_show_rate is 18% under the applicable <= 20% rule. Leave $43.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_54 in scope_309 at $80.00: cost per outcome is 4.08 USD and qualified demo no show rate is 17.31%, within the <= 20% rule. Fund ad_55 in scope_310 at $73.00: cost per outcome is 5.1 USD and qualified demo no show rate is 18%, within the <= 20% rule. Leave $43.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. The two-arm test needs $60.00. The $43.00 balance allows $15.50 per arm after any fixed fee, with a $17.00 shortfall. Not funded: ad_55 in scope_309, because 14/60 (23.33%) breaks the <= 20% qualified demo no show rate rule. What would change this: ad_54 in scope_309 has 9/52 for qualified demo no show rate; with the cohort unchanged, it still passes with 1 more, but not 2. What would change this: ad_55 in scope_310 has 9/50 for qualified demo no show rate; with the cohort unchanged, it still passes with 1 more, but not 2.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "Need to know which teams own your AI spend?" Variant: open with a direct invitation to the counted action (attended token spend demo) before the current message. Use only approved offer terms. Keep the CTA "Learn More".

### case_374

**Previous rationale**

The two-arm test needs $56.00. The $37.00 balance allows $10.50 per arm after any fixed fee, with a $19.00 shortfall. Fund ad_33 in scope_305 at $88.00. cost_per_outcome is 5 USD and eligible_case_return_rate is 6.38% under the applicable <= 10% rule. Fund ad_34 in scope_306 at $82.00. cost_per_outcome is 7.14 USD and eligible_case_return_rate is 6.82% under the applicable <= 10% rule. Leave $37.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_33 in scope_305 at $88.00: cost per outcome is 5 USD and eligible case return rate is 6.38%, within the <= 10% rule. Fund ad_34 in scope_306 at $82.00: cost per outcome is 7.14 USD and eligible case return rate is 6.82%, within the <= 10% rule. Leave $37.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. The two-arm test needs $56.00. The $37.00 balance allows $10.50 per arm after any fixed fee, with a $19.00 shortfall. Not funded: ad_34 in scope_305, because 7/55 (12.73%) breaks the <= 10% eligible case return rate rule. What would change this: ad_33 in scope_305 has 3/47 for eligible case return rate; with the cohort unchanged, it still passes with 1 more, but not 2. What would change this: ad_34 in scope_306 has 3/44 for eligible case return rate; with the cohort unchanged, it still passes with 1 more, but not 2.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "Find the Stack Leatherette case for your phone model and pick the colour that suits you." Variant: open with a direct invitation to the counted action (retained stack case order) before the current message. Use only approved offer terms.

### case_446

**Previous rationale**

The two-arm test needs $54.00. The $54.00 balance allows $27.00 per arm after any fixed fee, with a $0.00 headroom. Fund ad_102 in scope_323 at $51.00. cost_per_outcome is 5.05 USD and paid_pickup_cancellation_rate is 4.17% under the applicable <= 8% rule. Fund ad_101 in scope_324 at $71.00. cost_per_outcome is 7.07 USD and paid_pickup_cancellation_rate is 6.67% under the applicable <= 8% rule. Leave $54.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_102 in scope_323 at $51.00: cost per outcome is 5.05 USD and paid pickup cancellation rate is 4.17%, within the <= 8% rule. Fund ad_101 in scope_324 at $71.00: cost per outcome is 7.07 USD and paid pickup cancellation rate is 6.67%, within the <= 8% rule. Leave $54.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. The two-arm test needs $54.00. The $54.00 balance allows $27.00 per arm after any fixed fee, with a $0.00 headroom. Not funded: ad_101 in scope_323, because 6/56 (10.71%) breaks the <= 8% paid pickup cancellation rate rule. What would change this: ad_102 in scope_323 has 2/48 for paid pickup cancellation rate; with the cohort unchanged, it still passes with 1 more, but not 2. What would change this: ad_101 in scope_324 has 3/45 for paid pickup cancellation rate; with the cohort unchanged, one more counted case would break it.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "Which tiramisu tea are you picking up?" Variant: open with a direct invitation to the counted action (fulfilled paid featured tiramisu drink order) before the current message. Use only approved offer terms.

### case_598

**Previous rationale**

The two-arm test needs $56.00. The $65.00 balance allows $24.50 per arm after any fixed fee, with a $9.00 headroom. Fund ad_33 in scope_303 at $60.00. cost_per_outcome is 5 USD and eligible_case_return_rate is 6.38% under the applicable <= 10% rule. Fund ad_34 in scope_304 at $82.00. cost_per_outcome is 7.14 USD and eligible_case_return_rate is 6.82% under the applicable <= 10% rule. Leave $65.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms.

**New rationale**

Fund ad_33 in scope_303 at $60.00: cost per outcome is 5 USD and eligible case return rate is 6.38%, within the <= 10% rule. Fund ad_34 in scope_304 at $82.00: cost per outcome is 7.14 USD and eligible case return rate is 6.82%, within the <= 10% rule. Leave $65.00 unallocated where no further eligible, capped spend is supported by the confirmed metrics and booking terms. The two-arm test needs $56.00. The $65.00 balance allows $24.50 per arm after any fixed fee, with a $9.00 headroom. Not funded: ad_34 in scope_303, because 7/55 (12.73%) breaks the <= 10% eligible case return rate rule. What would change this: ad_33 in scope_303 has 3/47 for eligible case return rate; with the cohort unchanged, it still passes with 1 more, but not 2. What would change this: ad_34 in scope_304 has 3/44 for eligible case return rate; with the cohort unchanged, it still passes with 1 more, but not 2.

**Previous creative edit**

Keep the current offer and existing call to action. Test putting the qualifying action in the first line.

**New creative edit**

Control keeps the current opening "Find the Stack Leatherette case for your phone model and pick the colour that suits you." Variant: open with a direct invitation to the counted action (retained stack case order) before the current message. Use only approved offer terms.
