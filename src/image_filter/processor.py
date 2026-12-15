"""Stateful loading, transformation and saving of RGB images."""
from collections.abc import Callable
from pathlib import Path

import numpy as np
from PIL import Image

from ._validation import file_path, validate_image


class ImageProcessor:
    """Manage an independent RGB image and apply transformations.

    Args:
        image: Nonempty uint8 RGB array. The processor stores a copy.

    Examples:
        >>> import numpy as np
        >>> from image_filter import ImageProcessor, invert
        >>> processor = ImageProcessor(np.zeros((1, 1, 3), dtype=np.uint8))
        >>> processor.apply(invert).image.tolist()
        [[[255, 255, 255]]]
    """

    def __init__(self, image: np.ndarray) -> None:
        self._image = validate_image(image).copy()

    @classmethod
    def from_file(cls, path: str | Path) -> "ImageProcessor":
        """Load a local image and convert it to RGB.

        Args:
            path: Existing image file path.

        Returns:
            A processor containing the decoded image.

        Examples:
            >>> from image_filter import ImageProcessor
            >>> callable(ImageProcessor.from_file)
            True
        """
        with Image.open(file_path(path)) as image:
            return cls(np.array(image.convert("RGB")))

    @property
    def image(self) -> np.ndarray:
        """Return a copy of the current RGB image.

        Returns:
            Independent uint8 RGB array.

        Examples:
            >>> import numpy as np
            >>> from image_filter import ImageProcessor
            >>> ImageProcessor(np.zeros((1, 2, 3), dtype=np.uint8)).image.shape
            (1, 2, 3)
        """
        return self._image.copy()

    def apply(self, filter_fn: Callable[..., np.ndarray], **kwargs: object) -> "ImageProcessor":
        """Apply a filter and update state after validating its result.

        Args:
            filter_fn: Callable accepting an RGB array and returning an RGB array.
            **kwargs: Additional keyword arguments passed to the filter.

        Returns:
            This processor, allowing chained calls.

        Examples:
            >>> import numpy as np
            >>> from image_filter import ImageProcessor, adjust_brightness
            >>> p = ImageProcessor(np.ones((1, 1, 3), dtype=np.uint8))
            >>> p.apply(adjust_brightness, factor=2).image.tolist()
            [[[2, 2, 2]]]
        """
        if not callable(filter_fn):
            raise TypeError("filter_fn must be callable")
        result = validate_image(filter_fn(self._image.copy(), **kwargs))
        if result.shape != self._image.shape:
            raise ValueError("filter must preserve image shape")
        self._image = result.copy()
        return self

    def save(self, path: str | Path) -> None:
        """Save the current image using the format inferred from the suffix.

        Args:
            path: Destination path with a supported image extension.

        Returns:
            None.

        Examples:
            >>> from tempfile import TemporaryDirectory
            >>> from pathlib import Path
            >>> import numpy as np
            >>> from image_filter import ImageProcessor
            >>> with TemporaryDirectory() as directory:
            ...     ImageProcessor(np.zeros((1, 1, 3), dtype=np.uint8)).save(Path(directory) / "a.png")
        """
        Image.fromarray(self._image).save(file_path(path))
