"""Regression tests compatible with unittest and pytest."""
import tempfile
import unittest
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from image_filter import (
    ImageProcessor, adjust_brightness, adjust_contrast, channel_histograms,
    channel_statistics, gaussian_blur, grayscale, invert, plot_histograms, plot_image,
)


class ImageFilterTests(unittest.TestCase):
    def setUp(self):
        self.image = np.array([[[0, 10, 20], [100, 110, 120]]], dtype=np.uint8)

    def test_filters_preserve_input_and_contract(self):
        original = self.image.copy()
        for fn, kwargs in [(grayscale, {}), (invert, {}), (adjust_brightness, {"factor": 2}),
                           (adjust_contrast, {"factor": 2}), (gaussian_blur, {"radius": 1})]:
            with self.subTest(filter=fn.__name__):
                result = fn(self.image, **kwargs)
                self.assertEqual(result.shape, self.image.shape)
                self.assertEqual(result.dtype, np.uint8)
                np.testing.assert_array_equal(self.image, original)
                self.assertFalse(np.shares_memory(result, self.image))

    def test_known_transformations(self):
        np.testing.assert_array_equal(invert(self.image), 255 - self.image)
        np.testing.assert_array_equal(adjust_brightness(self.image, 0), np.zeros_like(self.image))
        np.testing.assert_array_equal(adjust_brightness(self.image, 1), self.image)
        np.testing.assert_array_equal(adjust_contrast(self.image, 1), self.image)
        np.testing.assert_array_equal(gaussian_blur(self.image, 0), self.image)
        gray = grayscale(self.image)
        np.testing.assert_array_equal(gray[..., 0], gray[..., 1])
        np.testing.assert_array_equal(gray[..., 1], gray[..., 2])

    def test_invalid_images(self):
        for image, error in [(None, TypeError), (np.zeros((2, 2)), ValueError),
                             (np.zeros((0, 2, 3), dtype=np.uint8), ValueError),
                             (np.zeros((2, 2, 3)), TypeError)]:
            with self.subTest(image=image):
                for fn in [grayscale, invert, channel_statistics, channel_histograms, plot_image, plot_histograms]:
                    with self.assertRaises(error):
                        fn(image)

    def test_invalid_parameters(self):
        for fn, key in [(adjust_brightness, "factor"), (adjust_contrast, "factor"), (gaussian_blur, "radius")]:
            for value, error in [(-1, ValueError), (float("nan"), ValueError),
                                 (float("inf"), ValueError), ("1", TypeError), (True, TypeError)]:
                with self.subTest(fn=fn.__name__, value=value):
                    with self.assertRaises(error):
                        fn(self.image, **{key: value})

    def test_statistics_and_histogram(self):
        stats = channel_statistics(self.image)
        self.assertEqual(stats["red"], {"mean": 50., "std": 50., "min": 0., "max": 100.})
        hist = channel_histograms(self.image)
        self.assertEqual(hist.shape, (3, 256))
        np.testing.assert_array_equal(hist.sum(axis=1), [2, 2, 2])
        self.assertEqual(hist[1, 10], 1)
        self.assertEqual(hist[2, 120], 1)

    def test_processor_state_and_roundtrip(self):
        p = ImageProcessor(self.image)
        p.image[:] = 0
        np.testing.assert_array_equal(p.image, self.image)
        with self.assertRaises(ValueError):
            p.apply(lambda image: image[:0])
        np.testing.assert_array_equal(p.image, self.image)
        with self.assertRaises(TypeError):
            p.apply(None)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.png"
            p.apply(invert).save(path)
            np.testing.assert_array_equal(ImageProcessor.from_file(path).image, 255 - self.image)
            with self.assertRaises(FileNotFoundError):
                ImageProcessor.from_file(Path(directory) / "missing.png")

    def test_plots(self):
        ax = plot_image(self.image)
        self.assertEqual(len(ax.images), 1)
        self.assertIs(plot_histograms(self.image, ax=None).figure.__class__, ax.figure.__class__)
        with self.assertRaises(TypeError):
            plot_image(self.image, ax="invalid")
        plt.close("all")


if __name__ == "__main__":
    unittest.main()
