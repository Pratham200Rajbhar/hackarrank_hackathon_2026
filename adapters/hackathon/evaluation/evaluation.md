# Evaluation report

Independent evaluator (`code/evaluation/main.py`): every figure is re-derived straight from the SQLite files, without importing the agent's engine.

## Summary

- Scored cases evaluated: **500** (CSV coverage and case IDs match: **yes**)
- PASS: **500** (of which with notes: 0) · FAIL: **0**

## Regression on the 37 worked sample plans

| Check | Match |
|---|---|
| Allocations (ad, scope, USD) | 37/37 |
| Unallocated budget | 37/37 |
| Metric values, status and limit check | 37/37 |
| Comparison status and IDs | 37/37 |
| Creative recommendation present when expected | 37/37 |
| Mean evidence-source recall | 0.946 |

## What each verdict checks

- **Evidence**: campaign brief and case scopes were read; every dated query used the `as_of` cutoff; every cited ID exists and is not dated after `as_of`; each funded placement is backed by outcome and secondary reports.
- **Reasoning**: spend, outcome counts, rates, status and limit result recomputed from raw reports equal the reported metrics; analyzed comparisons use the recorded arms and arm spend; proposed tests are complete and test cost/balance recompute; creative timestamps and quoted lines exist in the data.
- **Decision**: allocations plus unallocated equal the budget; funded scopes are eligible, belong to the case and respect scope and ad caps; each funded placement meets the secondary limit on settled data and has confirmed outcomes; unspent money is flagged when compliant room remains.

## Verdicts

### case_36 — PASS
- Request: net_value on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-16, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_37 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-15, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_38 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-20, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_41 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-12, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_43 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-24, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_44 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-16, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_46 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-11, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_47 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-10, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_48 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-16, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_49 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-22, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_50 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $166, as_of 2026-01-27, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_52 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-22, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_54 — PASS
- Request: max_confirmed_outcomes on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-26, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_55 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-19, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_57 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-15, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_58 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-28, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_59 — PASS
- Request: net_value on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-24, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_60 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-23, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_61 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-17, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_62 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-07, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_63 — PASS
- Request: max_confirmed_outcomes on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-13, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_64 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-27, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_65 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-09, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_67 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-19, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_68 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-27, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_70 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-23, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_71 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-16, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_72 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-21, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_73 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-10, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_74 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-05, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_75 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-15, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_76 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-11, secondary approved_poster_share_of_qr_entries >= 88
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_77 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-22, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_78 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-25, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_80 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-24, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_81 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-17, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_82 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-06, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_83 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-22, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_85 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-17, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_86 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-07, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_87 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-02, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_88 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $166, as_of 2026-01-27, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_89 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-16, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_90 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-19, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_91 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $174, as_of 2026-04-07, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_93 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-06, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_94 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-22, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_99 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-20, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_100 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-05, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_101 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-24, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_102 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-02, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_103 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-15, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_106 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-18, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_107 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-27, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_109 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-07, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_111 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-15, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_112 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-20, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_113 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $174, as_of 2026-04-07, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_114 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-01, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_115 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-17, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_116 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-23, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_117 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-12, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_118 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-04, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_119 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-13, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_121 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $184, as_of 2026-09-23, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_122 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $176, as_of 2026-07-22, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_123 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-25, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_124 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-04, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_126 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-06, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_127 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-13, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_128 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-19, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_129 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-18, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_131 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-20, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_132 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-18, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_133 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-17, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_134 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-12, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_135 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-09, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_138 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $181, as_of 2026-12-09, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_139 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-24, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_140 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-08, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_141 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-26, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_142 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-09, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_143 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-04, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_145 — PASS
- Request: net_value on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-25, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_147 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-17, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_148 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-20, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_149 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-25, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_150 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-17, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_151 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-21, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_152 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-17, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_153 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $196, as_of 2026-01-13, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_155 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-19, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_156 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-17, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_157 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-16, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_158 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-17, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_160 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-13, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_161 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-26, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_162 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-24, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_164 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-29, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_165 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-06, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_166 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-07, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_168 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-11, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_169 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-22, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_170 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-25, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_171 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-18, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_172 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-22, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_173 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-19, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_175 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-14, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_176 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-28, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_177 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-16, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_178 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-22, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_179 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-20, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_180 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-20, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_182 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $196, as_of 2026-01-13, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_183 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-19, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_184 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-25, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_188 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-15, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_189 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-13, secondary correct_practice_org_share_of_workflow_starts >= 82
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_190 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-26, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_191 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-15, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_192 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-16, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_193 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-26, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_195 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-05, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_196 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-04, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_197 — PASS
- Request: max_confirmed_outcomes on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-24, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_198 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-05, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_199 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-18, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_200 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-04, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_201 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-25, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_202 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-18, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_205 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-15, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_207 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-25, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_208 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-14, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_209 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-15, secondary target_company_share_of_booked_demos >= 80
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_210 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-06, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_211 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-19, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_212 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-18, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_213 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-10, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_214 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-20, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_215 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-04, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_216 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-26, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_217 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-29, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_218 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-05, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_219 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-05, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_221 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-11, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_222 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-19, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_224 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-14, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_225 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-19, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_226 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-26, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_227 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-17, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_228 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-06, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_229 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-13, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_231 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-22, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_232 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-22, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_233 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $215, as_of 2026-03-11, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_234 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-07, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_235 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-13, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_236 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-04, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_237 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-11, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_238 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-14, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_240 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-10, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_241 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-20, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_242 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-16, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_243 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-21, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_244 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-21, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_245 — PASS
- Request: net_value on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-15, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_246 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-08, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_247 — PASS
- Request: max_confirmed_outcomes on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-27, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_249 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-05, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_250 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-16, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_251 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-08, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_253 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-16, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_254 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-05, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_255 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-10, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_256 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-18, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_257 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-17, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_258 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-22, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_260 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-19, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_261 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-28, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_263 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-07, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_264 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-18, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_265 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-14, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_266 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-14, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_267 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-21, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_268 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-13, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_270 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-25, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_272 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-18, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_273 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-20, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_274 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-31, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_275 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-26, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_276 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-21, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_277 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-15, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_281 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-06, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_282 — PASS
- Request: net_value on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-15, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_283 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-28, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_285 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-21, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_287 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-23, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_288 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-15, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_289 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-09, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_290 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-06, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_291 — PASS
- Request: net_value on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-07, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_293 — PASS
- Request: max_confirmed_outcomes on `first_fulfilled_attributed_app_order`, budget $120, as_of 2026-06-02, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 22/22 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_294 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-14, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 23/23 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_295 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-30, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_296 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-17, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_297 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-08, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_298 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-13, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_299 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-10, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_300 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-25, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_302 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-17, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_303 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-15, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_304 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-19, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_305 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-29, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_306 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-19, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_307 — PASS
- Request: max_confirmed_outcomes on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-26, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_308 — PASS
- Request: max_confirmed_outcomes on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-27, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_309 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-08, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_311 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-25, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_312 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-17, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_313 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-01, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_314 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-15, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_315 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-14, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_316 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-21, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_317 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-14, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 23/23 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_318 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-07, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_319 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-04, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_320 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-14, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_322 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-26, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_323 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-29, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_325 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-23, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_326 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-09, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_327 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-17, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_328 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-14, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_329 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-21, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_330 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-10, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_331 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-21, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_332 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-19, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_333 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-19, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_334 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-10, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_335 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-14, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_336 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-19, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_337 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-21, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_339 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-18, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_340 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-07, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_342 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-25, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_343 — PASS
- Request: net_value on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-03, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_346 — PASS
- Request: net_value on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-25, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_347 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-07, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_348 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-13, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_349 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-20, secondary intended_audience_share_of_delivered_guides >= 80
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_350 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-05, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_351 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-07, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_352 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $215, as_of 2026-03-11, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_353 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-22, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_354 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-17, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_355 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-14, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_358 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-13, secondary correct_practice_org_share_of_workflow_starts >= 82
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_359 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-18, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_360 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-20, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_361 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-21, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_362 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-07, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_364 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-21, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_365 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-06, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_366 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-11, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_367 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-03, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_370 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-25, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_371 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-26, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_372 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-17, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_374 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $207, as_of 2026-05-13, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_375 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-04, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_376 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-23, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_377 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-06, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_378 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-25, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_379 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-08, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_380 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-11, secondary approved_poster_share_of_qr_entries >= 85
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_382 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-23, secondary first_attempt_assigned_test_link_share >= 95
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_383 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-17, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_384 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-27, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_385 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-15, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_386 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-21, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_387 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-04, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_388 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-19, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_389 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-15, secondary target_company_share_of_booked_demos >= 75
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_390 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-14, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_391 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-03, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_392 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-18, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_393 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-30, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_394 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-05, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_395 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-21, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_396 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-20, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_397 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-07, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_398 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-07, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_399 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-20, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_400 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-20, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_401 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-19, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_402 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-16, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_404 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-16, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_406 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-04, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_407 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-18, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_408 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-08, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_409 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-29, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_411 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-20, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_412 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-05, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_413 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-09, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_414 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $184, as_of 2026-09-23, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_415 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-19, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_416 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-21, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_417 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-22, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_418 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-19, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_419 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-28, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_421 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-18, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_422 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-27, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_423 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-16, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_424 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-22, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_425 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-18, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_426 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $181, as_of 2026-12-09, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_427 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-09, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_429 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-23, secondary first_attempt_assigned_test_link_share >= 94
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 12/12 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_430 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-17, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_431 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-20, secondary intended_audience_share_of_delivered_guides >= 84
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_432 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-09, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_433 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-22, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_434 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-18, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_435 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-03, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_436 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-17, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_437 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-08, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_438 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-10, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_440 — PASS
- Request: max_confirmed_outcomes on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-13, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_441 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-20, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_442 — PASS
- Request: max_confirmed_outcomes on `first_fulfilled_attributed_app_order`, budget $120, as_of 2026-06-02, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 22/22 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_443 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-16, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_444 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-18, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_446 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $176, as_of 2026-07-22, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_447 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-30, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_448 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-18, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_449 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-26, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_450 — PASS
- Request: cost_per_outcome on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-08, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_451 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-18, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_452 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-21, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 22/22 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_453 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-18, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_454 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-06, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_455 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-19, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_456 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-26, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_457 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-22, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_458 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-19, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_459 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-22, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_460 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-20, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_461 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-18, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_462 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-17, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_463 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-24, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_464 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-19, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_465 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-04, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_466 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-20, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_467 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-03, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_468 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-18, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_469 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-08, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_470 — PASS
- Request: net_value on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-24, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 12/12 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_471 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-16, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_472 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-17, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_473 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-05, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_474 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-20, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_477 — PASS
- Request: max_confirmed_outcomes on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-04, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_479 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-17, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_480 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-08, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_481 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-25, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_482 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-22, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_483 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-20, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_484 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-18, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_485 — PASS
- Request: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`, budget $120, as_of 2026-08-23, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_486 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-18, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_487 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-27, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_488 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-23, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_490 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $204, as_of 2026-04-22, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_491 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-28, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_492 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-18, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_494 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-20, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_495 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-25, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_497 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-08, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_498 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-16, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_499 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-25, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_500 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-11, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_501 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-18, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_502 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-31, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_503 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-09, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_505 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-15, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_507 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-08, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_510 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-29, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_512 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-17, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_513 — PASS
- Request: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`, budget $135, as_of 2026-07-24, secondary paid_pickup_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_514 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-24, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_515 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-19, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_516 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-18, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_517 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-17, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_518 — PASS
- Request: net_value on `retained_order_with_featured_creme_bar`, budget $160, as_of 2026-05-07, secondary featured_bar_substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_519 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-21, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_520 — PASS
- Request: max_confirmed_outcomes on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-04, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_521 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-26, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_522 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-23, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_523 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-17, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_525 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-21, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_526 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-15, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_528 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-17, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_529 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-24, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_531 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-24, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_532 — PASS
- Request: net_value on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-16, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_533 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-24, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_534 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-29, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_535 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-15, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_536 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-23, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_537 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-14, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_538 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-12, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_539 — PASS
- Request: cost_per_outcome on `confirmed_eligible_kit_request`, budget $120, as_of 2026-01-30, secondary kit_eligibility_rejection_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_541 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-14, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_542 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-25, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_543 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-20, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_544 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-15, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_545 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-14, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_546 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-12, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_547 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-20, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_548 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-06, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_550 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-19, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_551 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-10, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_552 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-16, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_553 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-15, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_554 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-06, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_555 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-15, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_556 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-12, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_557 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-17, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_559 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-16, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_561 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-19, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_562 — PASS
- Request: cost_per_outcome on `attended_qualified_token_spend_demo`, budget $130, as_of 2026-01-17, secondary qualified_demo_no_show_rate <= 20
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_565 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-28, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_567 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-05, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_568 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-16, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_569 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-16, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_570 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-04, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_571 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-09, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_572 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-27, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_573 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-08, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_574 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-14, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_575 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $150, as_of 2026-05-14, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_576 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-08, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_577 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-20, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_578 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-21, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_579 — PASS
- Request: cost_per_outcome on `unique_confirmed_intended_guide_download`, budget $140, as_of 2026-02-20, secondary failed_guide_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_580 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-05, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_581 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-18, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_582 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-23, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_584 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-25, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_585 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-15, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_586 — PASS
- Request: max_confirmed_outcomes on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-24, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_587 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-11, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_588 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-25, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_589 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-17, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_590 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-29, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_591 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-18, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_592 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $204, as_of 2026-04-22, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_593 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-14, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_595 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-21, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 22/22 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_596 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-27, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_597 — PASS
- Request: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`, budget $125, as_of 2026-12-16, secondary late_gift_fulfillment_rate <= 6
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_598 — PASS
- Request: cost_per_outcome on `retained_eligible_stack_case_order`, budget $207, as_of 2026-05-13, secondary eligible_case_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 28/28 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_599 — PASS
- Request: cost_per_outcome on `first_confirmed_two_channel_cross_post`, budget $135, as_of 2026-04-09, secondary two_channel_publication_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_600 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-15, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_601 — PASS
- Request: cost_per_outcome on `first_fulfilled_attributed_app_order`, budget $130, as_of 2026-06-06, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_602 — PASS
- Request: cost_per_outcome on `verified_first_sandbox_campaign_published`, budget $120, as_of 2026-08-28, secondary first_sandbox_publish_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_603 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-19, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_604 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-21, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_605 — PASS
- Request: cost_per_outcome on `fulfilled_featured_multipack_order`, budget $145, as_of 2026-12-17, secondary stock_related_cancellation_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_606 — PASS
- Request: net_value on `retained_eligible_playset_order`, budget $125, as_of 2026-12-20, secondary late_gift_delivery_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_607 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-08, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_608 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-14, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_609 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-11, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_610 — PASS
- Request: net_value on `retained_eligible_coastal_collection_order`, budget $155, as_of 2026-06-19, secondary coastal_collection_return_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 20/20 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_611 — PASS
- Request: cost_per_outcome on `first_submitted_review_of_passing_agent_change`, budget $125, as_of 2026-10-09, secondary first_exercise_test_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_612 — PASS
- Request: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`, budget $145, as_of 2026-03-13, secondary number_transfer_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_613 — PASS
- Request: cost_per_outcome on `verified_first_published_working_project`, budget $145, as_of 2026-02-07, secondary post_publish_verification_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_614 — PASS
- Request: cost_per_outcome on `confirmed_eligible_gift_claim`, budget $135, as_of 2026-12-11, secondary rejected_eligible_area_claim_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_617 — PASS
- Request: cost_per_outcome on `retained_eligible_air_monarch_iv_order`, budget $125, as_of 2026-09-24, secondary eligible_air_monarch_iv_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_618 — PASS
- Request: cost_per_outcome on `retained_eligible_fold8_switcher_order`, budget $160, as_of 2026-03-24, secondary eligible_fold8_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_619 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-01, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_620 — PASS
- Request: cost_per_outcome on `eligible_attributed_first_app_open`, budget $140, as_of 2026-09-16, secondary install_eligibility_rejection_rate <= 5
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_621 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-17, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_622 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-15, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_624 — PASS
- Request: cost_per_outcome on `retained_eligible_soundgear_clips_order`, budget $150, as_of 2026-07-17, secondary eligible_soundgear_clips_return_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_625 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-24, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_626 — PASS
- Request: net_value on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-03, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_627 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-13, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 24/24 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_628 — PASS
- Request: cost_per_outcome on `fulfilled_eligible_first_grocery_order`, budget $160, as_of 2026-07-01, secondary substitution_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_629 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-23, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_631 — PASS
- Request: cost_per_outcome on `fulfilled_first_app_order_from_new_install`, budget $130, as_of 2026-10-14, secondary seven_day_uninstall_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 27/27 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_632 — PASS
- Request: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`, budget $155, as_of 2026-04-25, secondary dealer_no_show_rate <= 18
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_634 — PASS
- Request: cost_per_outcome on `first_completed_eligible_trade_in_estimate`, budget $155, as_of 2026-11-04, secondary invalid_estimate_rate <= 8
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_635 — PASS
- Request: cost_per_outcome on `first_verified_assigned_workflow_after_install`, budget $130, as_of 2026-11-11, secondary workflow_verification_failure_rate <= 12
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 18/18 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_638 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-22, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_639 — PASS
- Request: cost_per_outcome on `verified_eligible_in_store_purchase`, budget $150, as_of 2026-05-22, secondary invalid_campaign_code_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_640 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-20, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_641 — PASS
- Request: cost_per_outcome on `first_paid_delivered_eligible_app_order`, budget $120, as_of 2026-11-20, secondary first_order_delivery_failure_rate <= 10
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_642 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-24, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)

### case_643 — PASS
- Request: cost_per_outcome on `first_completed_assigned_test_mode_checkout`, budget $140, as_of 2026-10-24, secondary live_mode_misrouting_rate <= 2
- Reason: Evidence, reasoning and decision checks all passed.
- Steps checked: 21/21 passed (evidence retrieval → recomputed metrics → comparisons/creative → decision limits)
