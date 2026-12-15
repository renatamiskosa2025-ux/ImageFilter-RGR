"""Tests for editor processing and safe export."""
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

from image_filter.gui import _render, _replace_png, _save_new


class EditorTests(unittest.TestCase):
    def test_default_and_inversion(self):
        image = np.array([[[10, 20, 30]]], dtype=np.uint8)
        np.testing.assert_array_equal(_render(image, 1, 1, 0, False, False), image)
        np.testing.assert_array_equal(_render(image, 1, 1, 0, False, True), 255 - image)
        np.testing.assert_array_equal(image, [[[10, 20, 30]]])

    def test_unique_export_and_update(self):
        image = np.zeros((2, 2, 3), dtype=np.uint8)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "photo.jpg"
            source.write_bytes(b"original")
            first = _save_new(image, source)
            second = _save_new(image, source)
            self.assertNotEqual(first, second)
            _replace_png(255 - image, first)
            with Image.open(first) as saved:
                np.testing.assert_array_equal(np.array(saved), 255 - image)
            self.assertEqual(source.read_bytes(), b"original")


if __name__ == "__main__":
    unittest.main()
