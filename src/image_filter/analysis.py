"""Descriptive statistics for RGB images."""
import numpy as np

from ._validation import validate_image


def channel_statistics(image: np.ndarray) -> dict[str, dict[str, float]]:
    """Calculate population statistics for each RGB channel.

    Args:
        image: Nonempty uint8 RGB array.

    Returns:
        Mapping from red, green and blue to mean, std, min and max.

    Examples:
        >>> import numpy as np
        >>> from image_filter import channel_statistics
        >>> channel_statistics(np.zeros((1, 1, 3), dtype=np.uint8))["red"]["mean"]
        0.0
    """
    pixels = validate_image(image).reshape(-1, 3)
    return {
        name: {"mean": float(values.mean()), "std": float(values.std()),
               "min": float(values.min()), "max": float(values.max())}
        for name, values in zip(("red", "green", "blue"), pixels.T)
    }


def channel_histograms(image: np.ndarray) -> np.ndarray:
    """Count the intensity values in each RGB channel.

    Args:
        image: Nonempty uint8 RGB array.

    Returns:
        Integer array of shape (3, 256), with one row per channel.

    Examples:
        >>> import numpy as np
        >>> from image_filter import channel_histograms
        >>> channel_histograms(np.zeros((2, 2, 3), dtype=np.uint8))[:, 0].tolist()
        [4, 4, 4]
    """
    pixels = validate_image(image).reshape(-1, 3)
    return np.stack([np.bincount(values, minlength=256) for values in pixels.T])
