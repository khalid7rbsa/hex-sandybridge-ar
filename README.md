# Hex v3.9.1 — نسخة عربية (AVX) للأجهزة ذات العتاد القديم

نسخة من Hex مبنية من المصدر للأجهزة ذات العتاد القديم: AVX فقط، بدون AVX2 أو F16C أو FMA أو BMI2 أو Vulkan، مع تعريب كامل للواجهة وهوية Khalid7rbsa. الملفات غير موقّعة رقمياً (Unsigned).

## التحميل

[صفحة الإصدار v3.9.1-sandybridge-avx-ar](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/tag/v3.9.1-sandybridge-avx-ar)

| الملف | التحميل المباشر | الحجم | SHA-256 |
| :--- | :---: | :---: | :--- |
| `hex-setup-3.9.2-windows-x64.exe` | [تحميل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex-setup-3.9.2-windows-x64.exe) | 33,628,838 بايت | `16A0701B35FA3FB4B7D8AD7D8F879C379CD317F8B71A8F66274BCD4AAD21167D` |

> ⚠️ **الملفات غير موقّعة رقمياً (Unsigned).** قد يعرض Windows SmartScreen تحذيراً. اختر **More info** ثم **Run anyway**، وتحقّق من بصمة SHA-256 أعلاه قبل التشغيل.

```powershell
Get-FileHash .\hex-setup-3.9.2-windows-x64.exe -Algorithm SHA256
```

## المواصفات

- **الاسم:** `hex-setup-3.9.2-windows-x64.exe` (ضغط `lzma2/max`).
- **المعمارية:** x64 — أساس Sandy Bridge / AVX.
- **الواجهة:** عربية كاملة (RTL).
- **الهوية:** Khalid7rbsa.
- **التثبيت:** يثبّت `%APPDATA%\hex\hex.exe` (تثبيت للمستخدم الحالي بلا صلاحيات مسؤول).
- **الترقية:** يزيل التخطيط القديم (`versions`، `bin`، `updates`، `hex-console.exe`) والاختصار القديم.
- **البيانات:** يبقي الإعدادات والسجل والنماذج في مكانها.
- **التحديث التلقائي:** معطّل.

**بصمة الملف الداخلي بعد التثبيت (ليست بصمة المثبّت):** `hex.exe` بحجم 126,983,680 بايت وبصمة `0B3DA003DE2772AF675A20F07F99A59BB65C297D7BA9307979A434BB2FE58228`.

## ما تم إنجازه

- بناء يعمل على معالجات AVX فقط مع تعطيل AVX2 وF16C وFMA وBMI2.
- إزالة متطلبات Vulkan؛ التفريغ الصوتي على المعالج.
- تعريب كامل للواجهة (2207 سلسلة نصية مع دعم RTL).
- تعطيل التحديث التلقائي.
- مثبّت جديد يثبّت `hex.exe` فقط ويزيل التخطيط القديم دون المساس ببيانات المستخدم.

## النموذج

النموذج المختار لهذا الجهاز: **Qwen3-ASR 0.6B** (بديل أخف: Cohere Transcribe 2 Nano). راجع قسم النماذج في الإعدادات (`Settings ← Speech engine`) والتوثيق المحلي في `docs/` و`src/transcription/models.rs`.

## لقطات الشاشة

![إعدادات Hex بالعربية](screenshots/01-settings.png)

![منتقي نماذج الكلام بالعربية](screenshots/02-models.png)

## English summary

An unofficial Windows x64 build of Hex for legacy-hardware systems: AVX only, with no AVX2, F16C, FMA, BMI2 or Vulkan, a complete Arabic (RTL) interface, and Khalid7rbsa branding. The binaries are unsigned.

**Download:** [Release v3.9.1-sandybridge-avx-ar](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/tag/v3.9.1-sandybridge-avx-ar)

| File | Download | Size | SHA-256 |
| :--- | :---: | :---: | :--- |
| `hex-setup-3.9.2-windows-x64.exe` | [Download](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex-setup-3.9.2-windows-x64.exe) | 33,628,838 bytes | `16A0701B35FA3FB4B7D8AD7D8F879C379CD317F8B71A8F66274BCD4AAD21167D` |

> ⚠️ **Unsigned.** Windows SmartScreen may warn; choose **More info** then **Run anyway**, and verify the SHA-256 above.

**Specs:** x64 (Sandy Bridge / AVX), full Arabic UI, Khalid7rbsa identity, installs `%APPDATA%\hex\hex.exe` per user, removes the old layout (`versions`, `bin`, `updates`, `hex-console.exe`) and keeps settings and models. Self-updater off.

**Installed file checksum (not the installer's):** `hex.exe`, 126,983,680 bytes, `0B3DA003DE2772AF675A20F07F99A59BB65C297D7BA9307979A434BB2FE58228`.

**Screenshots:** [settings](screenshots/01-settings.png) · [speech models](screenshots/02-models.png)

MIT licensed. Not affiliated with Anomaly Innovations.
