<div dir="rtl">

# Hex v3.9.1 — نسخة عربية للأجهزة ذات العتاد القديم

## ما هو Hex وما غرضه الحقيقي

**Hex** هو في أصله أداة إملاء صوتي (Dictation / Speech-to-Text) تهدف إلى تحويل الكلام إلى نص بسرعة ليستخدم مباشرة في سياق العمل اليومي بدل تعطيل المستخدم بنوافذ تفريغ منفصلة أو نسخ ولصق متكرر. يركز الغرض الحقيقي للأداة على اختصار زمن الإدخال النصي ودعم مسارات متعددة للتفريغ الصوتي والنماذج بينما يقدم هذا المستودع بناءً مخصّصًا (**Hex v3.9.1 — AVX فقط**) لنظام Windows x64 بواجهة عربية لتشغيله على المعالجات الأقدم التي تفتقر إلى AVX2 وFMA وF16C وBMI2 (ودون دعم Vulkan 1.2 على GPU).

## What Hex Is and Its Core Purpose

Originally, **Hex** is a voice dictation / speech-to-text utility built to turn spoken words into usable text in the flow of work, avoiding the friction of separate transcription apps or manual copy-paste loops. Its core purpose is fast text entry backed by modular transcription/model pipelines (`src/transcription/models.rs`), while this repository delivers a custom **Hex v3.9.1 (AVX-only)** Windows x64 build with an Arabic UI for legacy CPUs lacking AVX2, FMA, F16C, or BMI2 (and without GPU Vulkan 1.2).


بناء غير رسمي لنظام Windows x64 من Hex v3.9.1 موجّه للأجهزة ذات العتاد القديم (دعم AVX فقط؛ بدون AVX2 وF16C وFMA وBMI2 ودون دعم Vulkan 1.2 على GPU)، باللغة العربية فقط كلغة واجهة مع ملخص إنجليزي توضيحي.

[صفحة الإصدار](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/tag/v3.9.1-sandybridge-avx-ar) · [English](#english)

> **تنبيه:** الملفات التنفيذية غير موقّعة رقمياً، وقد يظهر تحذير Windows SmartScreen.
> **ملاحظة النماذج:** Qwen3-ASR 0.6B (أو بديل أخف: Cohere Transcribe 2 Nano) — راجع `src/transcription/models.rs` و`docs/`.

## التحميل وبصمات SHA-256

الإصدار: [`v3.9.1-sandybridge-avx-ar`](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/tag/v3.9.1-sandybridge-avx-ar)

| الملف | التحميل | SHA-256 |
| :--- | :---: | :--- |
| `hex.exe` | [تحميل مباشر](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex.exe) | `9DC7CBA01391BE7482C65C9E3E72D6F5F2B66253337C4C6A5BC64D128D0A4C88` |
| `hex-console.exe` | [تحميل مباشر](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex-console.exe) | `9C62DDF6310686FEA2705F442C8F7491EFAB7291BAE9818C0AC4DD80BCBAA99A` |
| `sha_hex.txt` | [تحميل مباشر](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_hex.txt) | مرفقات الإصدار |
| `sha_con.txt` | [تحميل مباشر](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_con.txt) | مرفقات الإصدار |

## لقطات الشاشة

### الإعدادات

[![الإعدادات](https://raw.githubusercontent.com/khalid7rbsa/hex-sandybridge-ar/master/screenshots/01-settings.png)](https://github.com/khalid7rbsa/hex-sandybridge-ar/blob/master/screenshots/01-settings.png)

[فتح الصورة بالحجم الكامل](https://github.com/khalid7rbsa/hex-sandybridge-ar/blob/master/screenshots/01-settings.png)

### النماذج

[![النماذج](https://raw.githubusercontent.com/khalid7rbsa/hex-sandybridge-ar/master/screenshots/02-models.png)](https://github.com/khalid7rbsa/hex-sandybridge-ar/blob/master/screenshots/02-models.png)

[فتح الصورة بالحجم الكامل](https://github.com/khalid7rbsa/hex-sandybridge-ar/blob/master/screenshots/02-models.png)

</div>

---

<div id="english" dir="ltr">

# Hex v3.9.1 - Legacy-Hardware Build (Arabic UI)

Unofficial Windows x64 build of Hex v3.9.1 targeting legacy-hardware systems (AVX only; no AVX2, F16C, FMA, or BMI2 (and without GPU Vulkan 1.2)) with Arabic UI localization (English summary provided for reference).

> **Warning:** Unsigned binaries (Windows SmartScreen may warn).
> **Model note:** Qwen3-ASR 0.6B (or lighter alternative: Cohere Transcribe 2 Nano) - see `src/transcription/models.rs` and `docs/`.

## Downloads & Checksums

Release: [`v3.9.1-sandybridge-avx-ar`](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/tag/v3.9.1-sandybridge-avx-ar)

| File | Download | SHA-256 |
| :--- | :---: | :--- |
| `hex.exe` | [Download](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex.exe) | `9DC7CBA01391BE7482C65C9E3E72D6F5F2B66253337C4C6A5BC64D128D0A4C88` |
| `hex-console.exe` | [Download](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex-console.exe) | `9C62DDF6310686FEA2705F442C8F7491EFAB7291BAE9818C0AC4DD80BCBAA99A` |
| `sha_hex.txt` | [Download](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_hex.txt) | Release asset |
| `sha_con.txt` | [Download](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_con.txt) | Release asset |

## Screenshots

### Settings

[![Settings](https://raw.githubusercontent.com/khalid7rbsa/hex-sandybridge-ar/master/screenshots/01-settings.png)](https://github.com/khalid7rbsa/hex-sandybridge-ar/blob/master/screenshots/01-settings.png)

[Open full image](https://github.com/khalid7rbsa/hex-sandybridge-ar/blob/master/screenshots/01-settings.png)

### Models

[![Models](https://raw.githubusercontent.com/khalid7rbsa/hex-sandybridge-ar/master/screenshots/02-models.png)](https://github.com/khalid7rbsa/hex-sandybridge-ar/blob/master/screenshots/02-models.png)

[Open full image](https://github.com/khalid7rbsa/hex-sandybridge-ar/blob/master/screenshots/02-models.png)

</div>
