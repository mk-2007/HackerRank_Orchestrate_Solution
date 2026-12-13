"""Check that each arm is bound to its own delivered frames."""
from copy import deepcopy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent import creative_observation
from creative_comparison import inspect_delivered_arms, recorded_differences, requests_delivered_comparison
from evaluation.relevance import check_delivered_creative


class FixtureInspector:
    def inspect(self, ad, segments, decode=False):
        start = segments[0]["segment_start_ms"] / 1000
        return [{"asset": ad["media_path"], "frames": [0.0, start]}], [b"opening", b"delivered"]


class DeliveredCreative(unittest.TestCase):
    def test_routes_comparison_of_delivered_media(self):
        self.assertTrue(requests_delivered_comparison("Compare what the two delivered cuts actually show."))
        self.assertFalse(requests_delivered_comparison("Compare the two market budgets for the same video."))
    def test_delivered_prompt_prioritizes_message_and_binds_to_selected_frame(self):
        class FixtureModel:
            def ask(self, prompt, data, images):
                self.prompt = prompt
                return {"frame": 2, "detail": 'The screen reads "Check your fit".'}

        views = [{"asset": "media/same.mp4", "ad_id": "ad_1", "second": second}
                 for second in (1.0, 2.0)]
        model = FixtureModel()
        output = creative_observation(model, views, [b"first", b"second"], delivered=True)
        self.assertIn("qualifiers and units", model.prompt)
        self.assertEqual(output["second"], 2.0)
        creative_observation(model, views, [b"first", b"second"])
        self.assertNotIn("qualifiers and units", model.prompt)

    def test_shared_video_is_reviewed_in_each_delivered_window(self):
        records = []
        for index, start in enumerate((1000, 7000), 1):
            records.append({
                "ad": {"ad_id": f"ad_{index}", "media_path": "media/same.mp4"},
                "delivery": {"delivery_id": f"delivery_{index}"},
                "scope": {"language": "English"},
                "comparisons": [{"comparison_id": "test_1", "arm_id": f"arm_{index}"}],
                "segments": [{"segment_start_ms": start, "segment_end_ms": start + 1000}],
            })

        def observe(views, images):
            self.assertEqual(images, [b"delivered"])
            return {**views[0], "detail": "Visible phone."}

        self.assertEqual(recorded_differences({"arm_1": records[:1], "arm_2": records[1:]}),
                         ["reported playback windows"])
        records[1]["scope"]["language"] = "Spanish"
        self.assertEqual(recorded_differences({"arm_1": records[:1], "arm_2": records[1:]}),
                         ["audience language", "reported playback windows"])
        findings = inspect_delivered_arms(records, {"test_1"}, FixtureInspector(), observe)
        self.assertEqual([item["observation"]["second"] for item in findings], [1.0, 7.0])
        trace = {"evidence": records, "delivered_creative": findings}
        plan = {
            "comparisons_json": [{"status": "analyzed", "comparison_id": "test_1", "finding":
                                  "arm_1 (delivery_1) showed media/same.mp4 at 1s: Visible phone. "
                                  "arm_2 (delivery_2) showed media/same.mp4 at 7s: Visible phone."}],
            "evidence_refs_json": [
                {"source_id": "delivery_1", "detail": "media/same.mp4 at 1s: Visible phone."},
                {"source_id": "delivery_2", "detail": "media/same.mp4 at 7s: Visible phone."},
            ],
        }
        self.assertEqual(check_delivered_creative(plan, trace), [])
        swapped = deepcopy(trace)
        swapped["delivered_creative"][1]["observation"]["second"] = 1.0
        self.assertTrue(check_delivered_creative(plan, swapped))
        self.assertTrue(check_delivered_creative(plan, {**trace, "delivered_creative": findings[:1]}))
