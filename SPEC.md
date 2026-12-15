# Image Filter — Project Specification

## Status

Implemented and tested. The authors approved continuing after the initial specification review.

## Project

Course: Special Programming Languages  
Topic: Image Filter — a Python package for image processing and analysis  
Authors: Лотоцька Анна and Місько Рената

## Problem and scope

Provide a reusable Python package for loading raster images, applying common filters, calculating descriptive image statistics and displaying results. The package targets small and medium local images for educational analysis. It includes a Tkinter desktop editor for interactive image adjustments. Machine learning and video processing are outside the scope.

## Architecture

Use Python 3.11 or later. The package uses Pillow for image input and output, NumPy for pixel calculations and Matplotlib for plots.

- `processor.py` — image loading, RGB representation, saving and orchestration.
- `filters.py` — independent functions for grayscale, brightness, contrast, Gaussian blur and inversion.
- `analysis.py` — channel statistics and intensity histograms.
- `visualization.py` — plotting images and histograms.
- `__init__.py` — explicit public exports.

Use a small object-oriented processor for image state and pure functions for transformations and analysis. Filter functions return new arrays and leave their inputs unchanged.

## Package layout

```text
ImageFilter/
  SPEC.md
  PROMPT_HISTORY.md
  README.md
  LICENSE
  pyproject.toml
  src/
    image_filter/
      __init__.py
      processor.py
      filters.py
      analysis.py
      visualization.py
  tests/
  notebooks/
    control_example.ipynb
  data/
```

## Data contract

The canonical image representation is a nonempty NumPy array of shape `(height, width, 3)` with dtype `uint8`, RGB channel order and values 0–255. Pillow images are converted to RGB when loaded. Grayscale output is represented as RGB with identical channels so it can pass through the same API. Histogram outputs have 256 bins for each RGB channel.

## Public API

| Object | Behavior |
| --- | --- |
| `ImageProcessor(image)` | Validate and store a copy of an RGB array. |
| `ImageProcessor.from_file(path)` | Load a local image using Pillow. |
| `ImageProcessor.image` | Return a copy of the current image. |
| `ImageProcessor.apply(filter_fn, **kwargs)` | Apply a compatible filter, validate its output and update the stored image. Return the processor for chaining. |
| `ImageProcessor.save(path)` | Save the current image to a supported format inferred from the path. |
| `grayscale(image)` | Convert RGB to luminance using Pillow and return RGB. |
| `adjust_brightness(image, factor)` | Multiply pixel values by a finite nonnegative factor, clip to 0–255 and return uint8. A factor of 1 preserves the image. |
| `adjust_contrast(image, factor)` | Apply Pillow contrast enhancement with a finite nonnegative factor. |
| `invert(image)` | Invert each RGB channel. |
| `gaussian_blur(image, radius)` | Apply Pillow Gaussian blur with a finite nonnegative radius in pixels. |
| `channel_statistics(image)` | Return mean, standard deviation, minimum and maximum for each RGB channel. Use population standard deviation. |
| `channel_histograms(image)` | Return pixel counts in an integer array of shape `(3, 256)`. |
| `plot_image(image, ax=None)` | Draw the image on a Matplotlib axes and return the axes. |
| `plot_histograms(image, ax=None)` | Draw RGB intensity histograms and return the axes. |

Type annotations and return structures are documented in the implementation. Public classes, methods and functions must have complete English docstrings with executable-style examples.

## Validation and errors

All public functions and methods validate their inputs, including image shape, dtype and nonempty dimensions. Invalid types raise `TypeError` and invalid values raise `ValueError`. Validate filter parameters and callable outputs before modifying processor state. File operations validate paths and preserve useful errors such as `FileNotFoundError` and `OSError`. Avoid silently ignoring failures. Internal validation helpers may be shared.

## Style and quality

Use idiomatic Python, type hints, descriptive names, small functions and consistent formatting. Avoid mutable default arguments. Keep dependencies limited to Pillow, NumPy and Matplotlib for runtime. Use pytest for tests and document installation and execution in the README.

## Acceptance criteria

1. Install the package from the project root and import its public API.
2. Test valid images, invalid shapes and dtypes, invalid filter parameters, file round trips and missing files.
3. Verify filters preserve shape and dtype, do not mutate inputs, and handle boundary values.
4. Verify statistics and histogram counts against a small known array. Each channel histogram must sum to the number of pixels.
5. Provide a notebook using a real image with documented source and permission or license. Show loading, filters, statistics, histograms and saved results.
6. Include an English README with the course, topic and author names in a separate heading, installation instructions, API examples and project structure.
7. Include a suitable open-source license and document the choice.
8. Record actual prompts, changes and test results in `PROMPT_HISTORY.md`. Prepare the report and repository publication after implementation and verification.

## Architecture review

The four-module architecture and dependencies were supplied by the authors. The implementation follows the reviewed architecture, including contrast and inversion from the original topic description.

## Course requirements and delivery plan

The supplied course requirements call for a package topic, a specification, an implementation, package documentation, a repository, a report and a defense. The authors must approve the architectural decisions. The assistant may then generate the implementation from the approved specification.

- Include validation of inputs in public functions and methods, with appropriate exceptions.
- Combine an object-oriented processor with independent transformation and analysis functions.
- Document all public classes, methods and functions with complete English docstrings and examples.
- Begin the README with a separate heading containing the course, topic and authors. Write the remaining README content and project documentation in English.
- Use a real image in the notebook. Record its source and permission or license, and include the image only if redistribution is permitted. Demonstrate loading, filtering, statistics, histograms and saving results.
- Include an open-source license and document its choice. MIT is used for the project code. Third-party images retain their own terms.
- Preserve actual input prompts, corrections, explanations and changes. Record test results only after running tests.
- After verification, prepare the report with a title page, problem statement, solution and architecture, generation prompts and changes, package structure and libraries, notebook content, conclusions and code appendices.
- Follow the supplied report formatting requirements: A4, Times New Roman 14 pt, 1.5 line spacing, justified paragraphs, paragraph indent of 1 as specified in the requirements, margins of 2 cm top, 3 cm bottom, 2 cm left and 1 cm right. Number figures within each section. Consolas is recommended for code.
- Repository publication and granting access to the `suntez` account are later steps. Confirm the account identity and repository access settings before granting access. The defense remains the authors' responsibility.

## Decisions for review

The authors specified the four modules and the three runtime libraries. The implementation uses the `src` layout, RGB data contract, five filters, channel statistics, 256-bin histograms, Matplotlib plotting functions, Python 3.11 minimum, pytest-compatible tests and MIT licensing. The example image is documented in data/ATTRIBUTION.md. The repository destination remains unconfigured.

## Desktop editor extension

The editor loads an image from a local file dialog, displays original and processed previews, and provides sliders and numeric inputs for brightness, contrast and blur. Grayscale and inversion are optional. Changes are debounced and processed in a background worker. Automatic PNG export creates a unique file beside the source and updates that file during the session. Save As can select another destination. The original is protected from replacement.
