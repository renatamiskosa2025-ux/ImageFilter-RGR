"""Matplotlib visualizations for images and RGB histograms."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes

from ._validation import validate_image
from .analysis import channel_histograms


def _axes(ax: Axes | None) -> Axes:
    """Return a validated axes or create a new one."""
    if ax is None:
        return plt.subplots()[1]
    if not isinstance(ax, Axes):
        raise TypeError("ax must be a Matplotlib Axes")
    return ax


def plot_image(image: np.ndarray, ax: Axes | None = None) -> Axes:
    """Display an RGB image on a Matplotlib axes.

    Args:
        image: Nonempty uint8 RGB array.
        ax: Optional destination axes.

    Returns:
        The axes containing the image.

    Examples:
        >>> import numpy as np
        >>> import matplotlib.pyplot as plt
        >>> from image_filter import plot_image
        >>> ax = plot_image(np.zeros((2, 2, 3), dtype=np.uint8))
        >>> plt.close(ax.figure)
    """
    image = validate_image(image)
    ax = _axes(ax)
    ax.imshow(image)
    ax.axis("off")
    return ax


def plot_histograms(image: np.ndarray, ax: Axes | None = None) -> Axes:
    """Plot RGB intensity counts on a Matplotlib axes.

    Args:
        image: Nonempty uint8 RGB array.
        ax: Optional destination axes.

    Returns:
        The axes containing three histogram curves.

    Examples:
        >>> import numpy as np
        >>> import matplotlib.pyplot as plt
        >>> from image_filter import plot_histograms
        >>> ax = plot_histograms(np.zeros((2, 2, 3), dtype=np.uint8))
        >>> plt.close(ax.figure)
    """
    counts = channel_histograms(image)
    ax = _axes(ax)
    for values, color in zip(counts, ("red", "green", "blue")):
        ax.plot(range(256), values, color=color, label=color)
    ax.set(xlabel="Intensity", ylabel="Pixel count", xlim=(0, 255))
    ax.legend()
    return ax
