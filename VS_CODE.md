# Run in Visual Studio Code

Open the extracted ImageFilter folder containing app.py and pyproject.toml.

## Setup

Use Python 3.11 or newer with Tkinter. In the VS Code terminal run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

On Windows, activate the environment with `.venv\Scripts\activate`.

## Desktop editor

Run

```bash
python app.py
```

Or select **Terminal > Run Task > Image Filter: Open editor**. The task uses python3 from the VS Code environment. Install the Microsoft Python extension and select the virtual environment if debugging is desired.

Choose **Відкрити фото**, then adjust brightness, contrast and blur using sliders or numeric fields. Press Enter to apply a typed number. The preview updates automatically. Use the checkboxes for grayscale and inversion.

With automatic saving enabled, the editor creates a PNG beside the source and updates it after each change. Existing files receive a numbered alternative. Use **Зберегти як…** to select another destination.

## Other tasks

Use **Image Filter: Run demo** to generate the comparison and histogram in results/. Use **Image Filter: Run tests** to run the automated tests.

## Build a macOS DMG

From the project root on macOS run

```bash
bash build_macos.sh
```

The script creates a temporary virtual environment, installs the package and PyInstaller, builds a windowed app and creates ImageFilter.dmg beside the script. Internet access is required for dependencies. The build uses the architecture of the selected python3. The script refuses to overwrite an existing DMG.

The resulting app is intended for local testing. Distribution to other Macs may require Developer ID signing and Apple notarization.
