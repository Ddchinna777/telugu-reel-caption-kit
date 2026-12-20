import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from caption_kit import build_caption, build_pinned_comment, slug_tag


class CaptionKitTests(unittest.TestCase):
    def test_slug_tag(self):
        self.assertEqual(slug_tag("Nanveeth the last baby dinosaur"),
                         "NanveethTheLastBabyDinosaur")

    def test_caption_contains_part_and_hashtags(self):
        caption = build_caption("My Series", 2, "Hook line!", ["Baby Dinosaur"])
        self.assertIn("My Series | PART 2", caption)
        self.assertIn("#Part2", caption)
        self.assertIn("#BabyDinosaur", caption)
        self.assertIn("#TeluguStories", caption)

    def test_pinned_comment(self):
        self.assertIn("guess comment", build_pinned_comment("Em jarugutundi?"))


if __name__ == "__main__":
    unittest.main()
