import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from explain import flip_points


def option(numerator, denominator):
    return {"key": ("scope_1", "ad_1"), "facts": {
        "secondary_status": "confirmed", "numerator": numerator, "denominator": denominator,
        "rate": Decimal(100 * numerator) / denominator}}


def line(operator, limit, numerator, denominator):
    request = {"secondary_operator": operator, "secondary_limit_pct": limit, "secondary_metric": "return_rate"}
    return flip_points(request, [option(numerator, denominator)], {("scope_1", "ad_1"): 1})[0]


class FlipPoints(unittest.TestCase):
    def test_ceiling_and_floor_boundaries(self):
        self.assertIn("one more counted case would break it", line("<=", "8", 8, 100))
        self.assertIn("with 1 more, but not 2", line("<", "8", 6, 100))
        self.assertIn("with 2 more, but not 3", line("<=", "8", 6, 100))
        self.assertIn("one fewer counted case would break it", line(">=", "75", 60, 80))


if __name__ == "__main__":
    unittest.main()
