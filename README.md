# Hex v3.9.1 — نسخة عربية للأجهزة ذات العتاد القديم

هذه نسخة من Hex v3.9.1 مبنية من المصدر، موجَّهة إلى الأجهزة ذات العتاد القديم التي تعتمد معمارية Sandy Bridge وتدعم AVX فحسب، من دون AVX2 أو F16C أو FMA أو BMI2 أو Vulkan، مع تعريب كامل للواجهة. الملفات التنفيذية **غير موقّعة رقمياً (Unsigned)**، وقد يعرض Windows SmartScreen تحذيراً عند تشغيلها.

## التحميل

تُنزَّل الملفات من الإصدار [v3.9.1-sandybridge-avx-ar](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/tag/v3.9.1-sandybridge-avx-ar):

| الملف | التحميل المباشر | SHA-256 |
| --- | --- | --- |
| `hex.exe` | [تنزيل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex.exe) | `9DC7CBA01391BE7482C65C9E3E72D6F5F2B66253337C4C6A5BC64D128D0A4C88` |
| `hex-console.exe` | [تنزيل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex-console.exe) | `9C62DDF6310686FEA2705F442C8F7491EFAB7291BAE9818C0AC4DD80BCBAA99A` |
| `sha_hex.txt` | [تنزيل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_hex.txt) | — |
| `sha_con.txt` | [تنزيل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_con.txt) | — |

> ⚠️ **الملفات غير موقّعة رقمياً (Unsigned binaries).** لم يتم توقيع `hex.exe` و`hex-console.exe`. تحقّق من بصمات SHA-256 أعلاه قبل التشغيل.

يُوضَع `hex.exe` و`hex-console.exe` في مجلد واحد، ويُعاد تسمية `hex-console.exe` إلى `hex.com` عند الرغبة في استخدام الأمر `hex` من الطرفية. ويتولى التشغيل الأول تنزيل نموذج الكلام.

```powershell
Get-FileHash .\hex.exe -Algorithm SHA256
Get-FileHash .\hex-console.exe -Algorithm SHA256
```

## ما تم إنجازه

- حُصر البناء في تعليمات AVX وحدها (Sandy Bridge)، مع تعطيل AVX2 وF16C وFMA وBMI2.
- أُزيلت متطلبات Vulkan، وأصبح التفريغ الصوتي يتم على المعالج.
- أُضيف تعريب كامل للواجهة (2207 سلسلة نصية، مع دعم اتجاه RTL).
- عُطِّل التحديث التلقائي.
- جرى التحقق من ملفات SHA-256 في الإصدار، وتصحيحها، وإعادة رفعها.
- النموذج المختار لهذا الجهاز: **Qwen3-ASR 0.6B** (بديل أخف: Cohere Transcribe 2 Nano). يُراجع قسم النماذج في الإعدادات (Settings ← Speech engine) والتوثيق المحلي في `docs/` و`src/transcription/models.rs` لمقارنة الأحجام واللغات المدعومة.

## صور الواجهة

![إعدادات Hex بالعربية](screenshots/01-settings.png)

![منتقي نماذج الكلام بالعربية](screenshots/02-models.png)

## English summary

An unofficial Windows x64 build of Hex v3.9.1, compiled from source for legacy-hardware systems (Sandy Bridge: AVX only, with no AVX2, F16C, FMA, BMI2 or Vulkan), with a complete Arabic (RTL) interface. The executables are **unsigned**, so Windows SmartScreen may warn.

Download from [v3.9.1-sandybridge-avx-ar](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/tag/v3.9.1-sandybridge-avx-ar): `hex.exe`, `hex-console.exe`, `sha_hex.txt` and `sha_con.txt`. Place both executables in one folder and rename `hex-console.exe` to `hex.com` to use the `hex` command from a terminal. The first run downloads the speech model.

What was done: restricted the build to AVX (Sandy Bridge) while disabling AVX2, F16C, FMA and BMI2; removed the Vulkan requirement so speech runs on the CPU; added a complete Arabic localization (2207 strings, RTL); disabled the self-updater; and verified, corrected and re-uploaded the release SHA-256 files. The model chosen for this machine is **Qwen3-ASR 0.6B** (a lighter alternative is Cohere Transcribe 2 Nano); see Settings → Speech engine and `docs/` or `src/transcription/models.rs` to compare sizes and supported languages.

Screenshots: [settings](screenshots/01-settings.png) · [speech models](screenshots/02-models.png)

MIT licensed. Not affiliated with Anomaly Innovations.
