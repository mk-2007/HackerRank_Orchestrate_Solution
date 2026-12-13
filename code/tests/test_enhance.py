import copy
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from enhance import Interrupted, ask_model, calculate, check_answer

FACTS = {
    "request": {"budget_usd": "155", "as_of": "2026-04-26"},
    "booking": [{"ad_variant_id": "ad_1", "scope": {"scope_id": "scope_2"}, "allocation_usd": 130.0}],
    "unallocated_usd": 25.0, "creative": None, "proposed_test": None,
    "placements": {"scope_2/ad_1": {}, "scope_2/ad_9": {}},
}
GOOD = {"asks": [{"ask": "split", "answer": "stated"}], "creative_change": None, "test": None,
        "rationale": "Fund ad_1 in scope_2 at $130 and keep $25 unallocated because no other placement "
                     "has confirmed support yet."}


class Checks(unittest.TestCase):
    def errors(self, extra="", **changes):
        answer = copy.deepcopy(GOOD)
        answer["rationale"] += extra
        answer.update(changes)
        return check_answer(answer, FACTS)

    def test_grounded_answer_passes(self):
        self.assertEqual(self.errors(), [])

    def test_invented_number_id_and_funding_are_rejected(self):
        self.assertTrue(self.errors(" It saved 47 orders."))
        self.assertTrue(self.errors(" Compare ad_77 next."))
        self.assertTrue(self.errors(" Also fund ad_9 now."))
        self.assertFalse(self.errors(" Do not fund ad_9."))

    def test_missing_booking_and_overclaim_are_rejected(self):
        self.assertTrue(self.errors(rationale="Hold the whole budget until more evidence arrives for this client "
                                              "and review the placements again later."))
        self.assertTrue(self.errors(" This proves the ad works."))
        self.assertTrue(self.errors(asks=[]))

    def test_creative_causation_requires_one_isolated_change(self):
        facts = copy.deepcopy(FACTS)
        facts["completed_comparisons"] = [{
            "comparison_id": "comparison_1", "arms": ["a", "b"],
            "finding": "confirmed confirmed confirmed confirmed",
        }]
        answer = copy.deepcopy(GOOD)
        answer["rationale"] += " The creative edit reduced costs."
        records = [{
            "comparison_id": "comparison_1", "arm_id": arm, "assignment_method": "randomly assigned",
            "changed_element": "Added an opening line to the copy.",
            "held_fixed": "Both arms shared audience, placement, offer, CTA and spend.",
        } for arm in ("a", "b")]
        self.assertEqual(check_answer(answer, facts, evidence=[{"comparisons": records}]), [])
        for verb in ("caused", "drove", "led to", "improved", "reduced", "lowered"):
            answer["rationale"] = GOOD["rationale"] + f" The creative edit {verb} lower costs."
            records[1]["changed_element"] = "Added an opening line to the copy. The CTA changed from A to B."
            self.assertIn("creative causal claim lacks an isolated recorded change",
                          check_answer(answer, facts, evidence=[{"comparisons": records}]))

    def test_affordability_question_requires_labeled_test_total(self):
        facts = copy.deepcopy(FACTS)
        facts["proposed_test"] = {"estimated_cost_usd": 25}
        question = "Can we afford the test?"
        self.assertIn("rationale must state the estimated test cost", check_answer(GOOD, facts, question))
        answer = {**GOOD, "rationale": GOOD["rationale"] + " The test needs $25.00."}
        self.assertEqual(check_answer(answer, facts, question), [])
        answer = {**GOOD, "rationale": GOOD["rationale"] + " The proposed test cannot cover the $25 estimated cost."}
        self.assertEqual(check_answer(answer, facts, question), [])
        self.assertEqual(check_answer(GOOD, facts, "Which ad should we book?"), [])

    def test_calculator_refuses_code(self):
        self.assertEqual(calculate("130/2")["value"], 65)
        self.assertIn("error", calculate("__import__('os')"))

    def test_quota_failure_stops_publication(self):
        class Quota:
            usage, last_failure = {"unresolved": 0}, ""

            def ask(self, *_):
                self.usage["unresolved"] += 1
                self.last_failure = "HTTP 429: daily quota"
                return {}

        with self.assertRaises(Interrupted):
            ask_model(Quota(), "p", {})


if __name__ == "__main__":
    unittest.main()
