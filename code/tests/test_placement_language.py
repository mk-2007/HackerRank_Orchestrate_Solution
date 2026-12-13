"""Exercise language checks against delivered text instead of locale or CTA."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from placement_language import body_copy_conflict


class BodyCopyLanguage(unittest.TestCase):
    def test_signed_non_latin_body_copy_requirement(self):
        note = "The inventory requires the offer explanation in Telugu body copy. Keep the English CTA."
        self.assertIn("Telugu body copy", body_copy_conflict(note, "Shop the first-order offer."))
        self.assertIsNone(body_copy_conflict(note, "ఈ ఆఫర్ చూడండి."))
        self.assertTrue(body_copy_conflict(note, ""))

    def test_english_approval_rejects_incompatible_script(self):
        note = "The partner signed off only the English body copy for this booking."
        self.assertTrue(body_copy_conflict(note, "ఈ ఆఫర్ చూడండి."))
        self.assertTrue(body_copy_conflict(note, "Brand ఈ ఆఫర్ చూడండి."))
        self.assertIsNone(body_copy_conflict(note, "Read this offer."))

    def test_general_language_mention_is_not_a_constraint(self):
        self.assertIsNone(body_copy_conflict("Compare the Hindi and English ads.", "Example."))
