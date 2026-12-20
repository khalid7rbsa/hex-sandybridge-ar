# Build Hex for Sandy Bridge: AVX + SSE4.2, no F16C/AVX2/BMI2/FMA.
# The original Hex installation is not touched.
$ErrorActionPreference = 'Stop'

$env:HEX_X86_BASELINE = 'sandybridge'
$env:TRANSCRIBE_CMAKE_ARGS = '-DGGML_NATIVE=OFF -DGGML_SSE42=ON -DGGML_AVX=ON -DGGML_F16C=OFF -DGGML_AVX2=OFF -DGGML_BMI2=OFF -DGGML_FMA=OFF'
$env:PATH = "$env:USERPROFILE\.cargo\bin;$env:LOCALAPPDATA\Microsoft\WinGet\Links;$env:PATH"

$vswhere = Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'
if (-not (Test-Path $vswhere)) { throw 'vswhere.exe not found; install Visual Studio Build Tools first.' }
$vs = & $vswhere -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath
if (-not $vs) { throw 'No Visual Studio installation with the C++ x64 tools.' }
$vcvars = Join-Path $vs 'VC\Auxiliary\Build\vcvars64.bat'
if (-not (Test-Path $vcvars)) { throw "vcvars64.bat not found at $vcvars" }

Write-Host "Using Visual Studio at $vs"
Write-Host "HEX_X86_BASELINE=$env:HEX_X86_BASELINE"
Write-Host "TRANSCRIBE_CMAKE_ARGS=$env:TRANSCRIBE_CMAKE_ARGS"

Set-Location $PSScriptRoot
$arguments = $args
if (-not $arguments) { $arguments = @('build', '--release', '--locked') }
$cargoArgs = $arguments -join ' '
cmd /c "`"$vcvars`" >nul && cargo $cargoArgs"
exit $LASTEXITCODE
