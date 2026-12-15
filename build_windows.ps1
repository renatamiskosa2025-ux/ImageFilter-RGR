param(
    [string]$PythonCommand = "python"
)

$ErrorActionPreference = "Stop"
if ($env:OS -ne "Windows_NT") {
    throw "Run this script on Windows."
}
$Root = $PSScriptRoot
$Output = Join-Path $Root "ImageFilter.exe"
if (Test-Path $Output) {
    throw "ImageFilter.exe already exists. Rename it before building again."
}
$Work = Join-Path ([System.IO.Path]::GetTempPath()) ("imagefilter-build-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $Work | Out-Null
try {
    $Venv = Join-Path $Work "venv"
    & $PythonCommand -m venv $Venv
    if ($LASTEXITCODE -ne 0) { throw "Could not create the virtual environment." }
    $Python = Join-Path $Venv "Scripts\python.exe"
    & $Python -m pip install --upgrade pip
    if ($LASTEXITCODE -ne 0) { throw "Could not upgrade pip." }
    & $Python -m pip install $Root pyinstaller
    if ($LASTEXITCODE -ne 0) { throw "Could not install dependencies." }
    Push-Location $Root
    try {
        & $Python -m unittest discover -s tests -v
        if ($LASTEXITCODE -ne 0) { throw "Tests failed." }
        & $Python -m PyInstaller --noconfirm --clean --onefile --windowed --name ImageFilter --paths (Join-Path $Root "src") --distpath (Join-Path $Work "dist") --workpath (Join-Path $Work "work") --specpath $Work (Join-Path $Root "app.py")
        if ($LASTEXITCODE -ne 0) { throw "PyInstaller failed." }
    } finally {
        Pop-Location
    }
    $Built = Join-Path $Work "dist\ImageFilter.exe"
    if (!(Test-Path $Built)) { throw "The executable was not produced." }
    [System.IO.File]::Copy($Built, $Output, $false)
    Write-Host "Created: $Output"
} finally {
    if (Test-Path $Work) {
        Remove-Item -Recurse -Force $Work
    }
}
