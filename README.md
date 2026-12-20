# Hex v3.9.1 — نسخة عربية لمعالجات Sandy Bridge

هذه نسخة من Hex v3.9.1 مبنية من المصدر للأجهزة ذات المعالجات القديمة مثل Intel Core i7-2670QM (معمارية Sandy Bridge، تدعم AVX فقط بدون AVX2 أو F16C أو FMA أو BMI2 أو Vulkan)، مع تعريب كامل للواجهة.

## التحميل

[الإصدار v3.9.1-sandybridge-avx-ar](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/tag/v3.9.1-sandybridge-avx-ar)

| الملف | التحميل المباشر | SHA-256 |
| --- | --- | --- |
| `hex.exe` | [تحميل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex.exe) | `9DC7CBA01391BE7482C65C9E3E72D6F5F2B66253337C4C6A5BC64D128D0A4C88` |
| `hex-console.exe` | [تحميل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex-console.exe) | `9C62DDF6310686FEA2705F442C8F7491EFAB7291BAE9818C0AC4DD80BCBAA99A` |
| `sha_hex.txt` | [تحميل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_hex.txt) | — |
| `sha_con.txt` | [تحميل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_con.txt) | — |

ضع `hex.exe` و`hex-console.exe` في مجلد واحد، وأعد تسمية `hex-console.exe` إلى `hex.com` إن أردت استخدام الأمر `hex` من الطرفية. أول تشغيل ينزّل نموذج الكلام.

## ماذا فعلنا

- خصّصنا البناء لمعالجات AVX فقط (Sandy Bridge) مع تعطيل AVX2 وF16C وFMA وBMI2.
- أزلنا متطلبات Vulkan؛ التفريغ الصوتي يعمل على المعالج.
- أضفنا تعريبًا كاملًا للواجهة (2207 سلسلة، مع دعم RTL).
- عطّلنا التحديث التلقائي.
- تحققنا من ملفات SHA-256 في الإصدار، وصححناها، وأعدنا رفعها.

## صور الواجهة

![إعدادات Hex بالعربية](screenshots/01-settings.png)

![منتقي نماذج الكلام بالعربية](screenshots/02-models.png)

## English summary

An unofficial Windows x64 build of Hex v3.9.1 for older CPUs such as the Intel Core i7-2670QM (Sandy Bridge: AVX only, no AVX2/F16C/FMA/BMI2, no Vulkan), with a full Arabic (RTL) interface.

Download from [v3.9.1-sandybridge-avx-ar](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/tag/v3.9.1-sandybridge-avx-ar): `hex.exe`, `hex-console.exe`, `sha_hex.txt`, `sha_con.txt`.

What changed: AVX-only build baseline; Vulkan removed; self-updater disabled; full Arabic localization; release SHA-256 files verified and re-uploaded.

Screenshots: [settings](screenshots/01-settings.png) · [speech models](screenshots/02-models.png)

MIT licensed. Not affiliated with Anomaly Innovations.
