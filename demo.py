"""Run the Image Filter control example from the project directory."""
from pathlib import Path

import matplotlib.pyplot as plt

from image_filter import (
    ImageProcessor, adjust_brightness, adjust_contrast, channel_statistics,
    gaussian_blur, grayscale, invert, plot_histograms, plot_image,
)


def main() -> None:
    """Load the sample, apply filters and save a comparison figure."""
    root = Path(__file__).resolve().parent
    output = root / "results"
    output.mkdir(exist_ok=True)
    image = ImageProcessor.from_file(root / "data" / "python_filtered.png").image
    variants = {
        "Original": image,
        "Grayscale": grayscale(image),
        "Brightness": adjust_brightness(image, 1.3),
        "Contrast": adjust_contrast(image, 1.5),
        "Blur": gaussian_blur(image, 3),
        "Inverted": invert(image),
    }
    figure, axes = plt.subplots(2, 3, figsize=(12, 8))
    for ax, (name, result) in zip(axes.flat, variants.items()):
        plot_image(result, ax)
        ax.set_title(name)
    figure.tight_layout()
    figure.savefig(output / "comparison.png", dpi=150)
    plt.close(figure)

    figure, ax = plt.subplots(figsize=(8, 4))
    plot_histograms(image, ax)
    figure.tight_layout()
    figure.savefig(output / "histogram.png", dpi=150)
    plt.close(figure)
    print(f"Image shape: {image.shape}")
    print("Channel statistics:", channel_statistics(image))
    print(f"Saved comparison.png and histogram.png in {output}")


if __name__ == "__main__":
    main()
