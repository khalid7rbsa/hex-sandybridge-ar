# Hex v3.9.1 — بناء مخصص لـ Sandy Bridge مع التعريب الكامل

بناء غير رسمي لـ [Hex](https://github.com/anomalyco/hex) الإصدار **v3.9.1** من المصدر الرسمي، معدّ ليعمل على معالج **Intel Core i7-2670QM (Sandy Bridge)** الذي يدعم **AVX فقط** بلا AVX2 أو F16C أو FMA، وبلا **Vulkan**، مع **واجهة عربية كاملة** باتجاه من اليمين إلى اليسار.

> **هذا البناء غير رسمي.** ليس تابعاً لشركة Anomaly Innovations ولا مدعوماً منها. Hex مرخّص بموجب MIT وحقوق المشروع الأصلي تبقى لأصحابها.

## التنزيل

كل الملفات من صفحة الإصدارات في هذا المستودع:

**https://github.com/khalid7rbsa/hex-sandybridge-ar/releases**

الإصدار الحالي: `v3.9.1-sandybridge-avx-ar`

| الملف | الوصف |
|---|---|
| `hex.exe` | التطبيق (واجهة رسومية) |
| `hex-console.exe` | نقطة الدخول الطرفية، وتُثبّت باسم `hex.com` |
| `sha_hex.txt` | بصمة SHA-256 لـ `hex.exe` |
| `sha_con.txt` | بصمة SHA-256 لـ `hex-console.exe` |

## العتاد المستهدف

| | |
|---|---|
| المعالج | Intel Core i7-2670QM — Sandy Bridge، 4 نوى / 8 خيوط، 2.2 GHz |
| دعم التعليمات | SSE4.2 و AVX فقط — **بلا** AVX2 / F16C / FMA / BMI2 |
| الرسوميات | Intel HD Graphics 3000 و NVIDIA GeForce GT 630M |
| Vulkan | غير متاح (GT 630M يوفّر Vulkan 1.0 وHex يحتاج 1.2) |
| النظام | Windows 10/11 — x64 |

## ما الذي تغيّر؟

### 1) توافق المعالج: AVX فقط

أضفنا أساس بناء `sandybridge`:

```
HEX_X86_BASELINE=sandybridge
TRANSCRIBE_CMAKE_ARGS=-DGGML_NATIVE=OFF -DGGML_SSE42=ON -DGGML_AVX=ON
  -DGGML_F16C=OFF -DGGML_AVX2=OFF -DGGML_BMI2=OFF -DGGML_FMA=OFF -DGGML_VULKAN=OFF
```

- `build.rs`: أساس `sandybridge` مع التحقق من كل الأعلام.
- `src/transcription/cpu_floor.rs`: حد CPU عند الإقلاع يتطلب SSE4.2 + AVX فقط بدل SSE4.2 + AVX + F16C.

الإعدادات الفعلية في `CMakeCache.txt` للبناء:

```
GGML_AVX=ON   GGML_AVX2=OFF   GGML_F16C=OFF   GGML_FMA=OFF
GGML_BMI2=OFF GGML_SSE42=ON   GGML_NATIVE=OFF GGML_VULKAN=OFF
```

### 2) تخطّي Vulkan

- أُزيلت ميزة `vulkan` من اعتماد `transcribe-cpp` الخاص بـ Windows x64.
- أُضيف `-DGGML_VULKAN=OFF`.
- `hex.exe` **لا يستورد** `vulkan-1.dll` (تم التحقق من جدول الاستيراد)، فلا حاجة إلى Vulkan SDK أو تعريف رسوميات حديث. التفريغ الصوتي يعمل على المعالج.

### 3) تعطيل التحديث التلقائي

البناء بأساس قديم يُعامل كـ `SourceBuild`، فلا يتحقق من التحديثات ولا ينزّلها ولا يستبدل نفسه بنسخة رسمية لا تعمل على هذا المعالج.

### 4) التعريب الكامل

- **2207 سلسلة عربية** تغطي الإعدادات والأوضاع والسجل والاجتماعات والاختصارات والتدوين ولقطات الشاشة والإعداد الأولي والأوامر الصوتية والرسائل.
- الملفان: `src/desktop/i18n/arabic.rs` و`src/desktop/i18n/arabic_more.rs`.
- دعم RTL كامل، والمصطلحات موحّدة: الإملاء، الاختصار، الإعدادات، المفردات، الاجتماعات، التدوين.
- تبقى أسماء المنتجات (Hex، OpenCode، Qwen3-ASR، Whisper، Cohere) وأسماء اللغات باللاتينية.

## الأداء

أرقام حقيقية من `process.log` على نفس الجهاز:

| القياس | Whisper large-v3-turbo | Qwen3-ASR 0.6B |
|---|---|---|
| تحميل النموذج أول مرة | 243,636 مللي ثانية | 2,024–4,845 مللي ثانية |
| تفريغ 2–3 ثوانٍ صوت | 203,000–360,000 مللي ثانية | 2,264–3,440 مللي ثانية |

زمن التفريغ الآن يقارب **1.0–1.5 ضعف مدة الكلام** بدل عشرات الأضعاف، أي تحسّن يقارب **70–100 مرة**. السبب الأساسي هو النموذج الأصغر، مع مساهمة تفعيل AVX.

## التثبيت

1. نزّل `hex.exe` و`hex-console.exe` من صفحة الإصدارات.
2. ضعهما في مجلد واحد، وأعد تسمية `hex-console.exe` إلى `hex.com`.
3. شغّل `hex.exe app`.

أو استخدم مثبّت Inno Setup إن كان مرفوعاً (`HexSetup-arabic-sandybridge.exe`): تثبيت للمستخدم الحالي بلا صلاحيات مسؤول في `%APPDATA%\hex\versions\3.9.1`، مع اختصار في قائمة ابدأ وإضافة `hex` إلى PATH.

أول تشغيل ينزّل نموذج الكلام (نحو 850 ميغابايت). الإعدادات والسجل والنماذج تبقى في `%APPDATA%\hex` و`%LOCALAPPDATA%\hex`.

## التحقق من البصمات

```
9DC7CBA01391BE7482C65C9E3E72D6F5F2B66253337C4C6A5BC64D128D0A4C88  hex.exe
9C62DDF6310686FEA2705F442C8F7491EFAB7291BAE9818C0AC4DD80BCBAA99A  hex-console.exe
```

تحقق في PowerShell:

```powershell
Get-FileHash .\hex.exe -Algorithm SHA256
Get-FileHash .\hex-console.exe -Algorithm SHA256
```

## البناء من المصدر

```powershell
# المتطلبات: Visual Studio Build Tools (C++)، Rust MSVC، CMake
$env:HEX_X86_BASELINE = "sandybridge"
$env:TRANSCRIBE_CMAKE_ARGS = "-DGGML_NATIVE=OFF -DGGML_SSE42=ON -DGGML_AVX=ON -DGGML_F16C=OFF -DGGML_AVX2=OFF -DGGML_BMI2=OFF -DGGML_FMA=OFF -DGGML_VULKAN=OFF"
cargo build --release --locked
cargo build --release --locked -p hex-console
```

## ملاحظات معروفة

- الملفات غير موقّعة رقميًا؛ قد يظهر تحذير SmartScreen.
- لا يمكن استخدام GPU للتفريغ على هذا العتاد.
- التحديث التلقائي متوقف عمداً.
- أسماء اللغات في القوائم تظهر بالإنجليزية.
- تحذيرات الميكروفون المتكررة مصدرها الجهاز/التعريف، وقد تفقد أجزاء من الصوت.

## الترخيص

MIT. راجع [LICENSE](LICENSE) و[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). لا يوجد أي ضمان.

---

# Hex v3.9.1 — Sandy Bridge build with full Arabic localization

An unofficial build of [Hex](https://github.com/anomalyco/hex) **v3.9.1** from the official source, tuned for an **Intel Core i7-2670QM (Sandy Bridge)** CPU that supports **AVX only** (no AVX2, F16C or FMA), with **Vulkan disabled** and a **complete Arabic (RTL) interface**.

> **Unofficial build.** Not affiliated with or supported by Anomaly Innovations. Hex is MIT-licensed; the upstream copyright stays with its authors.

## Download

Everything is on this repository's Releases page:

**https://github.com/khalid7rbsa/hex-sandybridge-ar/releases**

Current release: `v3.9.1-sandybridge-avx-ar`

| File | Description |
|---|---|
| `hex.exe` | The app (GUI) |
| `hex-console.exe` | The console entry point, installed as `hex.com` |
| `sha_hex.txt` | SHA-256 of `hex.exe` |
| `sha_con.txt` | SHA-256 of `hex-console.exe` |

## Target hardware

| | |
|---|---|
| CPU | Intel Core i7-2670QM — Sandy Bridge, 4 cores / 8 threads, 2.2 GHz |
| ISA | SSE4.2 + AVX only — **no** AVX2 / F16C / FMA / BMI2 |
| Graphics | Intel HD Graphics 3000 and NVIDIA GeForce GT 630M |
| Vulkan | Unavailable (the GT 630M offers Vulkan 1.0; Hex needs 1.2) |
| OS | Windows 10/11 x64 |

## What changed

### 1. CPU compatibility: AVX only

A new `sandybridge` build baseline:

```
HEX_X86_BASELINE=sandybridge
TRANSCRIBE_CMAKE_ARGS=-DGGML_NATIVE=OFF -DGGML_SSE42=ON -DGGML_AVX=ON
  -DGGML_F16C=OFF -DGGML_AVX2=OFF -DGGML_BMI2=OFF -DGGML_FMA=OFF -DGGML_VULKAN=OFF
```

- `build.rs`: accepts the `sandybridge` baseline and checks every flag.
- `src/transcription/cpu_floor.rs`: the startup floor asks for SSE4.2 + AVX instead of SSE4.2 + AVX + F16C.

The resulting `CMakeCache.txt` confirms:

```
GGML_AVX=ON   GGML_AVX2=OFF   GGML_F16C=OFF   GGML_FMA=OFF
GGML_BMI2=OFF GGML_SSE42=ON   GGML_NATIVE=OFF GGML_VULKAN=OFF
```

### 2. Vulkan skipped

- The `vulkan` feature was removed from the Windows x64 `transcribe-cpp` dependency.
- `-DGGML_VULKAN=OFF` was added.
- `hex.exe` does **not** import `vulkan-1.dll` (verified against its import table), so no Vulkan SDK or modern GPU driver is needed. Speech runs on the CPU.

### 3. Self-updater off

A build with an old baseline is treated as a `SourceBuild`, so it never checks for, downloads, or installs updates and never replaces itself with an official binary that would not start here.

### 4. Full Arabic localization

- **2207 Arabic strings** covering settings, modes, history, meetings, shortcuts, Annotate, screenshots, onboarding, voice commands and messages.
- Files: `src/desktop/i18n/arabic.rs` and `src/desktop/i18n/arabic_more.rs`.
- Full RTL support; consistent terminology (dictation, shortcut, settings, vocabulary, meetings, annotation).
- Product names (Hex, OpenCode, Qwen3-ASR, Whisper, Cohere) and language names stay in Latin script.

## Performance

Real numbers from `process.log` on the same machine:

| Measurement | Whisper large-v3-turbo | Qwen3-ASR 0.6B |
|---|---|---|
| First model load | 243,636 ms | 2,024–4,845 ms |
| Transcribe 2–3 s of audio | 203,000–360,000 ms | 2,264–3,440 ms |

Transcription now costs about **1.0–1.5× the audio duration** instead of tens of times, roughly a **70–100× improvement**. The smaller model is the main reason, with AVX helping too.

## Install

1. Download `hex.exe` and `hex-console.exe` from Releases.
2. Put them in one folder and rename `hex-console.exe` to `hex.com`.
3. Run `hex.exe app`.

Or use the Inno Setup installer if it is published (`HexSetup-arabic-sandybridge.exe`): a per-user install with no admin rights in `%APPDATA%\hex\versions\3.9.1`, a Start Menu shortcut and `hex` on PATH.

The first run downloads the speech model (~850 MB). Settings, history and models live in `%APPDATA%\hex` and `%LOCALAPPDATA%\hex`.

## Verify checksums

```
9DC7CBA01391BE7482C65C9E3E72D6F5F2B66253337C4C6A5BC64D128D0A4C88  hex.exe
9C62DDF6310686FEA2705F442C8F7491EFAB7291BAE9818C0AC4DD80BCBAA99A  hex-console.exe
```

In PowerShell:

```powershell
Get-FileHash .\hex.exe -Algorithm SHA256
Get-FileHash .\hex-console.exe -Algorithm SHA256
```

## Build from source

```powershell
# Requires Visual Studio Build Tools (C++), Rust MSVC and CMake.
$env:HEX_X86_BASELINE = "sandybridge"
$env:TRANSCRIBE_CMAKE_ARGS = "-DGGML_NATIVE=OFF -DGGML_SSE42=ON -DGGML_AVX=ON -DGGML_F16C=OFF -DGGML_AVX2=OFF -DGGML_BMI2=OFF -DGGML_FMA=OFF -DGGML_VULKAN=OFF"
cargo build --release --locked
cargo build --release --locked -p hex-console
```

## Known notes

- The binaries are unsigned; SmartScreen may warn.
- The GPU cannot be used for transcription on this hardware.
- The self-updater is intentionally off.
- Language names in menus stay in English.
- Repeated microphone warnings come from the device/driver and can drop parts of the audio.

## License

MIT. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). No warranty.
