"""Internal validation shared by the public API."""
from math import isfinite
from numbers import Real
from pathlib import Path

import numpy as np


def validate_image(image: np.ndarray) -> np.ndarray:
    """Check the RGB array contract."""
    if not isinstance(image, np.ndarray):
        raise TypeError("image must be a NumPy array")
    if image.ndim != 3 or image.shape[2] != 3 or min(image.shape[:2]) == 0:
        raise ValueError("image must have nonempty shape (height, width, 3)")
    if image.dtype != np.uint8:
        raise TypeError("image must have dtype uint8")
    return image


def nonnegative_number(value: Real, name: str) -> float:
    """Check a finite nonnegative real parameter."""
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")
    result = float(value)
    if not isfinite(result) or result < 0:
        raise ValueError(f"{name} must be finite and nonnegative")
    return result


def file_path(value: str | Path) -> Path:
    """Check a path-like string or Path."""
    if not isinstance(value, (str, Path)):
        raise TypeError("path must be a string or pathlib.Path")
    if isinstance(value, str) and not value.strip():
        raise ValueError("path must not be empty")
    return Path(value)
