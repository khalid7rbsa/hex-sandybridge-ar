# Dot-source me: . C:\Users\khali\hexbuild-sandy\env.ps1
$vcvars = "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat"
if (Test-Path $vcvars) {
    cmd /c "`"$vcvars`" >nul 2>&1 && set" | ForEach-Object {
        if ($_ -match '^([^=]+)=(.*)$') { Set-Item -Path "env:$($matches[1])" -Value $matches[2] }
    }
}
# Sandy Bridge baseline: SSE4.2 + AVX, but no F16C, AVX2, BMI2 or FMA.
# Vulkan is left off entirely; transcription runs on the CPU.
$env:HEX_X86_BASELINE = "sandybridge"
$env:TRANSCRIBE_CMAKE_ARGS = "-DGGML_NATIVE=OFF -DGGML_SSE42=ON -DGGML_AVX=ON -DGGML_F16C=OFF -DGGML_AVX2=OFF -DGGML_BMI2=OFF -DGGML_FMA=OFF -DGGML_VULKAN=OFF"
$env:CARGO_NET_GIT_FETCH_WITH_CLI = "false"
