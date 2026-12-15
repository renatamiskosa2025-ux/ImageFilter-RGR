# Спеціальні мови програмування
## Розрахункова робота «Image Filter — Python-пакет для обробки та аналізу зображень»
### Виконали Лотоцька Анна та Місько Рената

For Ukrainian setup and usage instructions, see [START_UA.md](START_UA.md).

## Overview

Image Filter is an educational Python package for loading RGB images, applying filters, calculating channel statistics and plotting histograms. Transformations return new arrays. The processor keeps its own copy of the image.

## Installation

Use Python 3.11 or newer. From the project directory, run

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
```

On Windows, activate the environment with ` .venv\Scripts\activate ` in Command Prompt. The import name is `image_filter`.

## Installers

Prebuilt files for Windows and macOS are in [installers](installers/README.md). SHA-256 checksums are included.

## Desktop editor

Run `python app.py` after installation, or select **Terminal > Run Task > Image Filter: Open editor** in VS Code. The editor requires Tkinter, included with standard Python installations on macOS and Windows. On Linux, install the Tkinter system package if needed.

Choose **Відкрити фото** to load an image. Adjust brightness, contrast and blur using sliders or numeric fields. Press Enter after typing a number. Grayscale and inversion are available as checkboxes. The original and processed images appear side by side.

Automatic saving is enabled by default. The first result is saved beside the source as `<name>_filtered.png`, with a numbered suffix if needed. Subsequent changes update that session's result. Turn off automatic saving or use **Зберегти як…** to choose a different location. The original is preserved.

## Quick start

```python
from image_filter import ImageProcessor, adjust_brightness, invert, channel_statistics

processor = ImageProcessor.from_file("data/grace_hopper.jpg")
processor.apply(adjust_brightness, factor=1.2)
print(channel_statistics(processor.image))
processor.apply(invert).save("result.png")
```

## API

| Object | Purpose |
| --- | --- |
| `ImageProcessor.from_file(path)` | Load a local image as RGB. |
| `ImageProcessor(image)` | Store a copy of a uint8 RGB array. |
| `processor.image` | Return a copy of the current image. |
| `processor.apply(filter_fn, **kwargs)` | Apply a shape-preserving filter. |
| `processor.save(path)` | Save the current image. |
| `grayscale(image)` | Convert to luminance in three channels. |
| `adjust_brightness(image, factor)` | Scale and clip intensities. |
| `adjust_contrast(image, factor)` | Adjust contrast with Pillow. |
| `gaussian_blur(image, radius)` | Apply Gaussian blur. |
| `invert(image)` | Invert RGB intensities. |
| `channel_statistics(image)` | Return mean, population standard deviation, minimum and maximum per channel. |
| `channel_histograms(image)` | Return a (3, 256) count array. |
| `plot_image(image, ax=None)` | Draw an image on a Matplotlib axes. |
| `plot_histograms(image, ax=None)` | Draw RGB count curves. |

All image arguments must be nonempty NumPy arrays of shape `(height, width, 3)` and dtype `uint8`. Invalid types raise `TypeError` and invalid values raise `ValueError`. Public docstrings contain additional examples.

## Example notebook

Run `jupyter notebook notebooks/control_example.ipynb` from the project root. The notebook uses the bundled real photograph and writes outputs to `results/`.

## Structure

```text
app.py                Desktop editor entry point
src/image_filter/     Package modules
tests/                Automated tests
notebooks/            Executed control example
data/                 Example image and attribution
SPEC.md               Architecture and requirements
PROMPT_HISTORY.md     Actual instructions and changes
```

## Image attribution

The example is the official US Navy portrait of Grace Hopper, distributed with Matplotlib as `grace_hopper.jpg`. The file was copied from Matplotlib's installed sample data. The source is identified in its JPEG comment as https://commons.wikimedia.org/wiki/File:Grace_Hopper.jpg . The portrait is marked public domain there as a US government work. See also the Naval History and Heritage Command collection at https://www.history.navy.mil/ . The code license does not change the image's status.

## License

The project code is available under the MIT License. See `LICENSE`.

## Repository submission

Create a private GitHub or GitLab repository under an account controlled by the authors. From this directory, initialize Git, commit the project and add the repository URL as the `origin` remote. Push the branch using the hosting provider's authentication method. Invite `suntez` only after verifying the account on the chosen service. GitLab offers a Developer role. On GitHub, choose an appropriate collaborator permission for the repository and verify the course requirement with the instructor.


## Завантажити ImageFilter

Оберіть версію для своєї операційної системи.

| Система | Завантаження |
| --- | --- |
| **Windows (x64)** | [⬇️ Завантажити ImageFilter.exe](./installers/windows/ImageFilter.exe?raw=1) |
| **macOS** | [⬇️ Завантажити ImageFilter.dmg](./installers/macos/ImageFilter.dmg?raw=1) |

На Windows відкрийте файл EXE. На macOS відкрийте DMG і перетягніть **Image Filter** у **Applications**.

[Інформація про файли та контрольні суми SHA-256](./installers/README.md)
