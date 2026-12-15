# Build ImageFilter for Windows

## On Windows

Install 64-bit Python 3.12 with Tcl/Tk and add Python to PATH. Open PowerShell in the project folder and run

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\build_windows.ps1
```

The script installs dependencies into a temporary environment, runs the tests, and builds `ImageFilter.exe` in the project folder. Internet access is required. The executable includes Python and the application dependencies. It is unsigned, so Windows may display a reputation warning. Test it on Windows before distributing it.

## From macOS using GitHub Actions

Place the project contents at the root of a GitHub repository, including the hidden `.github` folder. Enable Actions for the repository. In GitHub, open Actions, select Build Windows EXE, and choose Run workflow. After a successful run, download the ImageFilter-Windows-x64 artifact from the run page and extract it to obtain ImageFilter.exe.

The workflow uses a Windows x64 runner and is triggered manually. It has not been run in this environment.
