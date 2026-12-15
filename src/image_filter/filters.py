"""Pure RGB image transformations."""
from numbers import Real

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

from ._validation import nonnegative_number, validate_image


def grayscale(image: np.ndarray) -> np.ndarray:
    """Convert RGB to luminance and repeat it across three channels.

    Args:
        image: Nonempty uint8 RGB array.

    Returns:
        A new uint8 RGB array with identical channels.

    Examples:
        >>> import numpy as np
        >>> from image_filter import grayscale
        >>> grayscale(np.zeros((1, 1, 3), dtype=np.uint8)).shape
        (1, 1, 3)
    """
    return np.array(Image.fromarray(validate_image(image)).convert("L").convert("RGB"))


def adjust_brightness(image: np.ndarray, factor: Real) -> np.ndarray:
    """Scale RGB intensities and clip to the byte range.

    Args:
        image: Nonempty uint8 RGB array.
        factor: Finite nonnegative multiplier. One preserves the image.

    Returns:
        A new uint8 RGB array.

    Examples:
        >>> import numpy as np
        >>> from image_filter import adjust_brightness
        >>> adjust_brightness(np.full((1, 1, 3), 50, dtype=np.uint8), 2)[0, 0, 0]
        np.uint8(100)
    """
    image = validate_image(image)
    factor = nonnegative_number(factor, "factor")
    # Saturating the multiplier prevents overflow for extreme finite values.
    return np.clip(image.astype(np.float64) * min(factor, 255.0), 0, 255).astype(np.uint8)


def adjust_contrast(image: np.ndarray, factor: Real) -> np.ndarray:
    """Adjust contrast using Pillow's luminance-based enhancement.

    Args:
        image: Nonempty uint8 RGB array.
        factor: Finite nonnegative enhancement factor. One preserves contrast.

    Returns:
        A new uint8 RGB array.

    Examples:
        >>> import numpy as np
        >>> from image_filter import adjust_contrast
        >>> adjust_contrast(np.zeros((2, 2, 3), dtype=np.uint8), 1).shape
        (2, 2, 3)
    """
    image = validate_image(image)
    factor = nonnegative_number(factor, "factor")
    return np.array(ImageEnhance.Contrast(Image.fromarray(image)).enhance(factor))


def gaussian_blur(image: np.ndarray, radius: Real) -> np.ndarray:
    """Apply a Gaussian blur with Pillow.

    Args:
        image: Nonempty uint8 RGB array.
        radius: Finite nonnegative blur radius in pixels.

    Returns:
        A new uint8 RGB array.

    Examples:
        >>> import numpy as np
        >>> from image_filter import gaussian_blur
        >>> gaussian_blur(np.zeros((2, 2, 3), dtype=np.uint8), 1).shape
        (2, 2, 3)
    """
    image = validate_image(image)
    radius = nonnegative_number(radius, "radius")
    return np.array(Image.fromarray(image).filter(ImageFilter.GaussianBlur(radius)))


def invert(image: np.ndarray) -> np.ndarray:
    """Invert each RGB channel.

    Args:
        image: Nonempty uint8 RGB array.

    Returns:
        A new uint8 RGB array containing 255 minus each input value.

    Examples:
        >>> import numpy as np
        >>> from image_filter import invert
        >>> invert(np.zeros((1, 1, 3), dtype=np.uint8)).tolist()
        [[[255, 255, 255]]]
    """
    return np.array(ImageOps.invert(Image.fromarray(validate_image(image))))
