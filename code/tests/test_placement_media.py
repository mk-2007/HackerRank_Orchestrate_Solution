"""A signed video placement needs matching served evidence to receive spend."""
import sys
from copy import deepcopy
from pathlib import Path
import unittest
from tempfile import TemporaryDirectory
from unittest.mock import patch
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from decision import placement_conflicts
from evaluation.relevance import check_placement_media
from placement_media import still_text_crops, denser_samples, requires_served_video, verify_placement_media


class Inspector:
    def inspect(self, ad, segments, decode=False):
        return [{"asset": ad["media_path"], "frames": [0.0, 3.0]}], [b"preview", b"served"]


class FixtureModel:
    name = "fixture"

    def __init__(self, frame):
        self.frame = frame

    def ask(self, prompt, payload, images):
        if list(images) != [b"served"]:
            raise AssertionError("Preview frame must not be sent")
        return {"verdict": "cleared", "frames": [self.frame], "detail": 'Visible approved headline.'}


class MediaClearance(unittest.TestCase):
    def test_exact_image_count_and_required_button_are_hard_constraints(self):
        row = {"ad": {"media_path": "media/front.jpg\nmedia/back.jpg", "cta": "Learn More"},
               "limit": {"reason": "The placement accepts exactly one image. The destination requires Request a demo."}}
        self.assertTrue(placement_conflicts([row]))
        row["ad"]["media_path"] = "media/front.jpg"
        self.assertTrue(placement_conflicts([row]))
        row["ad"]["cta"] = "Request a demo"
        self.assertFalse(placement_conflicts([row]))

    def test_additional_samples_stay_inside_the_reported_window(self):
        self.assertEqual(denser_samples([{"segment_start_ms": 400, "segment_end_ms": 2000}]), [
            {"segment_start_ms": 400, "segment_end_ms": 1200},
            {"segment_start_ms": 1200, "segment_end_ms": 2000},
        ])
    def test_required_video_cues_survive_paraphrases(self):
        self.assertTrue(requires_served_video("The approved slot requires the presenter on screen."))
        self.assertTrue(requires_served_video("The slot is cleared only for a playback window showing the title."))
        self.assertFalse(requires_served_video("A preview video is attached for production reference."))
        self.assertFalse(requires_served_video("The existing booth cut remains approved for rollout."))
        self.assertTrue(requires_served_video(
            "The existing cut remains approved for rollout. The served window must show the product."
        ))
    def test_unverified_first_pass_can_clear_using_only_new_served_frames(self):
        class DenserInspector:
            def inspect(self, ad, segments, decode=False):
                points = [0.0] + [(s["segment_start_ms"] + s["segment_end_ms"]) / 2000 for s in segments]
                return [{"asset": ad["media_path"], "frames": points}], [b"frame"] * len(points)

        class ReviewModel:
            name = "fixture"

            def __init__(self):
                self.samples = []

            def ask(self, prompt, payload, images):
                points = [frame["second"] for frame in payload["frames"]]
                self.samples.append(points)
                if len(self.samples) == 1:
                    return {"verdict": "unverified", "frames": [], "detail": "Caption unclear."}
                return {"verdict": "cleared", "frames": [2], "detail": "The caption is readable."}

        model = ReviewModel()
        row = {"ad": {"ad_id": "ad_1", "media_path": "media/ad.mp4"},
               "delivery": {"delivery_id": "delivery_1"},
               "limit": {"limit_id": "limit_1", "reason": "The slot requires a readable caption on screen."},
               "segments": [{"segment_start_ms": 2000, "segment_end_ms": 4000}]}
        option = {"key": ("scope_1", "ad_1"), "eligible": True, "records": [row], "conflicts": []}
        checks = verify_placement_media([option], DenserInspector(), model)
        self.assertEqual(model.samples, [[3.0], [2.5, 3.5]])
        self.assertTrue(option["eligible"])
        self.assertEqual(checks[0]["proof"]["frames"][0]["second"], 3.5)

    def test_requires_indexed_proof_and_checks_raw_playback(self):
        row = {"ad": {"ad_id": "ad_1", "media_path": "media/ad.mp4"},
               "scope": {"scope_id": "scope_1"},
               "delivery": {"delivery_id": "delivery_1"},
               "limit": {"limit_id": "limit_1", "reason": "Apply the limit to the footage that actually played."},
               "segments": [{"segment_start_ms": 2500, "segment_end_ms": 3500}]}
        option = {"key": ("scope_1", "ad_1"), "eligible": True, "records": [row], "conflicts": []}
        good = verify_placement_media([option], Inspector(), FixtureModel(1))
        self.assertTrue(option["eligible"])
        rejected = deepcopy(option)
        verify_placement_media([rejected], Inspector(), FixtureModel(2))
        self.assertFalse(rejected["eligible"])
        plan = {"allocations_json": [{"scope": {"scope_id": "scope_1"}, "ad_variant_id": "ad_1"}],
                "evidence_refs_json": [{"source_id": "delivery_1", "detail":
                                       "Visible approved headline. Observed frames: media/ad.mp4 at 3s."}]}
        trace = {"evidence": [row], "media_clearance": good}
        self.assertEqual(check_placement_media(plan, trace), [])
        good[0]["proof"]["frames"][0]["second"] = 0.0
        self.assertTrue(check_placement_media(plan, trace))


class StillClearance(unittest.TestCase):
    def test_still_notes_are_checked_and_rejection_withholds_spend(self):
        self.assertTrue(requires_served_video("The visible cover must be the general edition."))
        self.assertFalse(requires_served_video("Signed spend clearance for this placement."))
        self.assertFalse(requires_served_video("Show the promise in copy and send no attached image or video."))

        class Stills:
            def inspect(self, ad, segments, decode=False):
                return [{"asset": ad["media_path"], "frames": [], "dimensions": [1, 1]}], [b"still"]

        class Refuses:
            name = "fixture"

            def ask(self, prompt, payload, images):
                return {"verdict": "unverified", "frames": [], "detail": "Wrong edition."}

        row = {"ad": {"ad_id": "ad_1", "media_path": "media/a.jpg"}, "delivery": {"delivery_id": "delivery_1"},
               "limit": {"limit_id": "limit_1", "reason": "The visible cover must be the general edition."},
               "segments": []}
        option = {"key": ("scope_1", "ad_1"), "eligible": True, "records": [row], "conflicts": []}
        with patch("placement_media.still_text_crops", return_value=[]):
            verify_placement_media([option], Stills(), Refuses())
        self.assertFalse(option["eligible"])


if __name__ == "__main__":
    unittest.main()

class StillTextCrop(unittest.TestCase):
    def test_crops_are_bound_to_the_same_original_still(self):
        from PIL import Image
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            asset = root / "served.png"
            Image.new("RGB", (600, 500), "white").save(asset)
            archive = SimpleNamespace(directory=root, media_paths=lambda _: iter([asset]))
            inspector = SimpleNamespace(archive=archive)
            view = {"asset": "served.png", "ad_id": "ad_1", "second": None}
            crops = still_text_crops({}, view, inspector)
            self.assertEqual(len(crops), 4)
            self.assertTrue(all(v["asset"] == view["asset"] and v["second"] is None for v, _ in crops))
            self.assertEqual(crops[-1][0]["crop_box_px"], [240, 200, 600, 500])
            self.assertEqual(still_text_crops({}, {**view, "asset": "preview.png"}, inspector), [])
