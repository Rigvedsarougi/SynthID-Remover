import tempfile
import unittest
from pathlib import Path
from PIL import Image, PngImagePlugin
from src.cleaner import clean_image

class CleanerTests(unittest.TestCase):
    def test_metadata_and_pixels(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "source.png"
            target = Path(folder) / "clean.png"
            img = Image.new("RGBA", (20, 30), (10, 20, 30, 100))
            metadata = PngImagePlugin.PngInfo()
            metadata.add_text("Comment", "private")
            img.save(source, pnginfo=metadata)
            clean_image(source, target)
            with Image.open(target) as result:
                self.assertEqual(result.size, img.size)
                self.assertEqual(result.tobytes(), img.tobytes())
                self.assertNotIn("Comment", result.info)
