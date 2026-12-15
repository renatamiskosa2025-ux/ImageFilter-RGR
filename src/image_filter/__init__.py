"""Public API for RGB image processing and analysis."""
from .analysis import channel_histograms, channel_statistics
from .filters import adjust_brightness, adjust_contrast, gaussian_blur, grayscale, invert
from .processor import ImageProcessor
from .visualization import plot_histograms, plot_image

__all__ = [
    "ImageProcessor", "grayscale", "adjust_brightness", "adjust_contrast",
    "gaussian_blur", "invert", "channel_statistics", "channel_histograms",
    "plot_image", "plot_histograms",
]
