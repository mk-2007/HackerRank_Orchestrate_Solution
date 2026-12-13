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
