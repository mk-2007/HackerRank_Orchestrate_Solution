"""Regression tests for test pricing asserted by the client."""
import sys
from copy import deepcopy
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation.relevance import check_visual_citation, explicit_test_price


class ExplicitTestPrice(unittest.TestCase):
    question = "Can we run a test at $27 of media per arm plus a one-time $6 setup fee?"

    def test_exact_budget_is_affordable(self):
        proposal = {"estimated_cost_usd": 60, "available_for_test_usd": 60, "fits_budget": True}
        self.assertEqual(explicit_test_price(self.question, [proposal], Decimal(60)), [])

    def test_fee_and_post_rollout_balance_are_independently_checked(self):
        omitted_fee = {"estimated_cost_usd": 54, "available_for_test_usd": 58, "fits_budget": True}
        wrong_balance = {"estimated_cost_usd": 60, "available_for_test_usd": 60, "fits_budget": True}
        correct = {"estimated_cost_usd": 60, "available_for_test_usd": 58, "fits_budget": False}
        for proposal in (omitted_fee, wrong_balance):
            self.assertTrue(explicit_test_price(self.question, [proposal], Decimal(58)))
        self.assertEqual(explicit_test_price(self.question, [correct], Decimal(58)), [])
        self.assertTrue(explicit_test_price(self.question, [], Decimal(58)))

class VisualCitation(unittest.TestCase):
    def test_source_ad_and_frame_timestamp_match(self):
        trace = {
            "creative_observation": {"asset": "media/clip.mp4", "ad_id": "ad_1", "second": 3.5,
                                     "detail": "A phone displaying an order screen."},
            "evidence": [{"ad": {"ad_id": "ad_1"}, "segments": [
                {"segment_report_id": "segment_1", "segment_start_ms": 3000, "segment_end_ms": 4000}
            ]}],
        }
        plan = {"creative_recommendations_json": [], "evidence_refs_json": [
            {"source_id": "segment_1", "detail": "media/clip.mp4 at 3.5s: A phone displaying an order screen."}
        ]}
        self.assertEqual(check_visual_citation(plan, trace), [])
        wrong_time = deepcopy(plan)
        wrong_time["evidence_refs_json"][0]["detail"] = plan["evidence_refs_json"][0]["detail"].replace("3.5s", "5s")
        wrong_ad = deepcopy(plan)
        wrong_ad["evidence_refs_json"][0]["source_id"] = "ad_2"
        self.assertTrue(check_visual_citation(wrong_time, trace))
        self.assertTrue(check_visual_citation(wrong_ad, trace))
